"""Run box rules and lot rules over a group's six lots, then write batch_report.json.

    python src/batch_checks.py data --out ket-qua/batch_report.json --flags ket-qua/flags.csv
    python src/batch_checks.py data --fixed ket-qua --out ket-qua/batch_report_sau_sua.json

`data` holds lo1 … lo6 from the coach's zip, each with prelabel.json and lidar/<frame>.bin.
With --fixed DIR, a lot whose DIR/lo<n>_fixed.json exists is read from that file instead.

Two kinds of rules, found by name:
  rule_*(box, ctx)        -> list of E codes for one box
  batch_rule_*(lot, ctx)  -> {"flag": bool, "type": "L-…", "evidence": {...}} for a whole lot
`lot` is the list of every box in the lot (all frames). `ctx` gives ctx.points_in(box),
ctx.ground_z(box) and ctx.neighbors(box, r), each read from the frame the box belongs to.
The starter ships three box rules from Day 24 and ONE lot rule (median box base per class).
The other lot rules, and the thresholds, are the group's work: write them from audit_plan.md.
"""

import argparse
import csv
import json
import math
from pathlib import Path
import re
import statistics
import sys

import numpy as np

# Table 4.3: (min, max) of length, width, height in metres
SIZES = {
    "Car": ((3.8, 5.3), (1.7, 2.1), (1.4, 2.1)),
    "Truck": ((2.0, 16.0), (1.5, 2.6), (0.8, 4.1)),
    "Bus": ((10.0, 18.5), (2.5, 3.1), (3.0, 3.5)),
    "Cyclist": ((1.6, 3.5), (0.5, 1.5), (1.4, 2.0)),
    "Pedestrian": ((0.3, 0.9), (0.3, 0.9), (0.9, 1.95)),
}
# Median box base (z - h/2) per class over the VF reference labels, in metres
REF_BASE = {"Car": -1.74, "Truck": -1.65, "Bus": -1.73, "Cyclist": -1.56, "Pedestrian": -1.46}
LOT_TYPES = ("L-YAW", "L-SIZE", "L-Z", "L-XY", "L-OTHER", "L-NONE")
MAX_RANGE = 50.0
MIN_CARS = 8             # H1, H2, H3: số box Car tối thiểu mỗi lô (và mỗi lô đối chiếu)
H1_ABS, H1_DIFF = 0.30, 0.20      # H1: |trung vị đáy - mặt đất| (m) và chênh với trung vị các lô đối chiếu (m)
H2_RATIO, H2_DIFF = 0.60, 0.25    # H2: tỉ lệ box ngoài Bảng 4.3 và chênh với trung vị các lô đối chiếu
H3_MIN_POINTS = 5                 # H3: số điểm LiDAR tối thiểu trong box
H3_ABS, H3_DIFF = 0.30, 0.15      # H3: độ lớn vector lệch tâm (m) và chênh với trung vị các lô đối chiếu (m)
H4_RADIUS, H4_FLIP_DEG = 8.0, 135 # H4: bán kính tìm Car (m), góc lệch yaw coi là quay ngược
H4_MIN_PAIRS = 6                  # H4: số cặp Cyclist-Car tối thiểu mỗi lô (và mỗi lô đối chiếu)
H4_RATE, H4_DIFF = 0.60, 0.25     # H4: tỉ lệ quay ngược và chênh với trung vị các lô đối chiếu


class LotContext:
    """Point clouds and boxes of one lot. Every method takes a box and uses that box's frame."""

    def __init__(self, lot_dir, boxes):
        self.lot_dir = Path(lot_dir)
        self.by_frame = {}
        for box in boxes:
            self.by_frame.setdefault(box["frame"], []).append(box)
        self._points = {}

    def points(self, frame):
        if frame not in self._points:
            path = self.lot_dir / "lidar" / f"{frame}.bin"
            if not path.is_file() or not path.stat().st_size or path.stat().st_size % 16:
                raise ValueError(f"{path}: thiếu hoặc sai kích thước BIN (float32 x 4)")
            self._points[frame] = np.fromfile(path, dtype="<f4").reshape(-1, 4)
        return self._points[frame]

    def footprint(self, box):
        pts = self.points(box["frame"])
        dx, dy = pts[:, 0] - box["x"], pts[:, 1] - box["y"]
        c, s = math.cos(box["yaw"]), math.sin(box["yaw"])
        return pts, abs(c * dx + s * dy), abs(-s * dx + c * dy)

    def points_in(self, box):
        pts, u, v = self.footprint(box)
        return pts[(u <= box["l"] / 2) & (v <= box["w"] / 2) & (abs(pts[:, 2] - box["z"]) <= box["h"] / 2)]

    def ground_z(self, box):
        """5th percentile of the ring 0–4 m around the footprint, or None when the ring is too sparse."""
        pts, u, v = self.footprint(box)
        l, w = box["l"] / 2, box["w"] / 2
        z = pts[(u <= l + 4) & (v <= w + 4) & ((u > l) | (v > w)), 2]
        if len(z) < 12:
            return None
        ground = float(np.percentile(z, 5))
        if np.count_nonzero((z >= ground - 0.1) & (z <= ground + 0.15)) < 12:
            return None
        return ground

    def neighbors(self, box, radius):
        return [o for o in self.by_frame.get(box["frame"], ()) if o is not box
                and math.hypot(o["x"] - box["x"], o["y"] - box["y"]) <= radius]


def base(box):
    return box["z"] - box["h"] / 2


# ---- Box rules (Day 24). Each returns a list of E codes. ----

def rule_base(box, ctx):
    ground = ctx.ground_z(box)
    return ["E2"] if ground is not None and abs(base(box) - ground) > 0.3 else []


def rule_size(box, ctx):
    bounds = [(low * 0.85, high * 1.15) for low, high in SIZES[box["label"]]]
    return ["E3"] if any(not low <= box[k] <= high for k, (low, high) in zip("lwh", bounds)) else []


def rule_points(box, ctx):
    # Few points are a reason to look for E6, but a real object far away or occluded also has few.
    return ["E6"] if len(ctx.points_in(box)) < 5 else []


# ---- Lot rules. Each returns {"flag", "type", "evidence"}. ----

def batch_rule_base(lot, ctx):
    """Example: median box base per class against REF_BASE. Threshold 0.25 m is a placeholder."""
    evidence, flag = {}, False
    for cls, ref in REF_BASE.items():
        values = [base(b) for b in lot if b["label"] == cls]
        if len(values) < 5:
            continue
        median = round(statistics.median(values), 3)
        evidence[f"median_base_{cls.lower()}"] = median
        evidence[f"n_{cls.lower()}"] = len(values)
        if abs(median - ref) > 0.25:
            flag = True
            evidence[f"ref_{cls.lower()}"] = ref
    return {"flag": flag, "type": "L-Z" if flag else "L-NONE", "evidence": evidence}


def _wrap_pi(angle):
    return (angle + math.pi) % math.tau - math.pi


def _stat(ctx, key, fn):
    cache = ctx.__dict__.setdefault("_stats", {})
    if key not in cache:
        cache[key] = fn()
    return cache[key]


def _own_and_peers(lot, ctx, key, fn):
    """Số đo của lô này và của 5 lô đối chiếu (ctx.peers do run() gán)."""
    own = _stat(ctx, key, lambda: fn(lot, ctx))
    peers = [_stat(pctx, key, lambda b=pboxes, c=pctx: fn(b, c))
             for pboxes, pctx in getattr(ctx, "peers", {}).values()]
    return own, peers


def _unchecked(evidence, reason):
    evidence["chua_kiem_duoc"] = reason
    return {"flag": False, "type": "L-NONE", "evidence": evidence}


# ----- H1: L-Z ở Car -----
def _stat_ground(boxes, ctx):
    diffs = []
    for b in boxes:
        if b["label"] != "Car":
            continue
        ground = ctx.ground_z(b)
        if ground is not None:
            diffs.append(base(b) - ground)
    return {"n": len(diffs), "median": statistics.median(diffs) if diffs else None}


def batch_rule_h1_ground(lot, ctx):
    own, peers = _own_and_peers(lot, ctx, "h1", _stat_ground)
    refs = [p["median"] for p in peers if p["n"] >= MIN_CARS]
    cars = [base(b) for b in lot if b["label"] == "Car"]
    evidence = {"n_car_ground": own["n"], "n_lo_doi_chieu": len(refs)}
    if cars:
        evidence["median_base_car"] = round(statistics.median(cars), 3)
        evidence["ref_base_car_readme"] = REF_BASE["Car"]
    if own["n"] < MIN_CARS or not refs:
        return _unchecked(evidence, "thiếu box Car đo được mặt đất hoặc thiếu lô đối chiếu")
    ref = statistics.median(refs)
    med = own["median"]
    evidence.update(median_base_minus_ground=round(med, 3), median_cac_lo_doi_chieu=round(ref, 3),
                    chenh=round(med - ref, 3))
    flag = abs(med) >= H1_ABS and abs(med - ref) >= H1_DIFF
    return {"flag": flag, "type": "L-Z" if flag else "L-NONE", "evidence": evidence}


# ----- H2: L-SIZE ở Car -----
def _stat_size(boxes, ctx):
    cars = [b for b in boxes if b["label"] == "Car"]
    if not cars:
        return {"n": 0}
    dims = SIZES["Car"]
    out = sum(any(not lo <= b[k] <= hi for k, (lo, hi) in zip("lwh", dims)) for b in cars)
    meds = {k: statistics.median(b[k] for b in cars) for k in "lwh"}
    median_out = any(not lo <= meds[k] <= hi for k, (lo, hi) in zip("lwh", dims))
    return {"n": len(cars), "ratio": out / len(cars), "meds": meds, "median_out": median_out}


def batch_rule_h2_size(lot, ctx):
    own, peers = _own_and_peers(lot, ctx, "h2", _stat_size)
    refs = [p["ratio"] for p in peers if p["n"] >= MIN_CARS]
    evidence = {"n_car": own["n"], "n_lo_doi_chieu": len(refs)}
    if own["n"] < MIN_CARS or not refs:
        return _unchecked(evidence, "thiếu box Car hoặc thiếu lô đối chiếu")
    ref = statistics.median(refs)
    evidence.update({f"median_{k}": round(v, 2) for k, v in own["meds"].items()})
    evidence.update(median_ngoai_bang=own["median_out"], ty_le_ngoai_bang=round(own["ratio"], 3),
                    median_ty_le_cac_lo_doi_chieu=round(ref, 3), chenh=round(own["ratio"] - ref, 3))
    flag = own["median_out"] and own["ratio"] >= H2_RATIO and own["ratio"] - ref >= H2_DIFF
    return {"flag": flag, "type": "L-SIZE" if flag else "L-NONE", "evidence": evidence}


# ----- H3: L-XY ở Car -----
def _stat_center(boxes, ctx):
    dxs, dys = [], []
    for b in boxes:
        if b["label"] != "Car":
            continue
        pts = ctx.points_in(b)
        if len(pts) < H3_MIN_POINTS:
            continue
        dxs.append(b["x"] - float(pts[:, 0].mean()))   # tâm box - tâm các điểm bên trong
        dys.append(b["y"] - float(pts[:, 1].mean()))
    if not dxs:
        return {"n": 0}
    mdx, mdy = statistics.median(dxs), statistics.median(dys)
    return {"n": len(dxs), "dx": mdx, "dy": mdy, "mag": math.hypot(mdx, mdy)}


def batch_rule_h3_center(lot, ctx):
    own, peers = _own_and_peers(lot, ctx, "h3", _stat_center)
    refs = [p["mag"] for p in peers if p["n"] >= MIN_CARS]
    evidence = {"n_car_du_diem": own["n"], "n_lo_doi_chieu": len(refs)}
    if own["n"] < MIN_CARS or not refs:
        return _unchecked(evidence, "thiếu box Car có đủ điểm hoặc thiếu lô đối chiếu")
    ref = statistics.median(refs)
    evidence.update(median_dx=round(own["dx"], 3), median_dy=round(own["dy"], 3),
                    do_lon=round(own["mag"], 3), median_do_lon_cac_lo_doi_chieu=round(ref, 3),
                    chenh=round(own["mag"] - ref, 3))
    flag = own["mag"] >= H3_ABS and own["mag"] - ref >= H3_DIFF
    return {"flag": flag, "type": "L-XY" if flag else "L-NONE", "evidence": evidence}


# ----- H4: L-YAW ở Cyclist -----
def _stat_yaw(boxes, ctx):
    pairs = flipped = 0
    for b in boxes:
        if b["label"] != "Cyclist":
            continue
        cars = [o for o in ctx.neighbors(b, H4_RADIUS) if o["label"] == "Car"]
        if not cars:
            continue
        near = min(cars, key=lambda o: math.hypot(o["x"] - b["x"], o["y"] - b["y"]))
        pairs += 1
        if abs(_wrap_pi(b["yaw"] - near["yaw"])) > math.radians(H4_FLIP_DEG):
            flipped += 1
    return {"pairs": pairs, "flipped": flipped, "rate": flipped / pairs if pairs else None}


def batch_rule_h4_yaw(lot, ctx):
    own, peers = _own_and_peers(lot, ctx, "h4", _stat_yaw)
    refs = [p["rate"] for p in peers if p["pairs"] >= H4_MIN_PAIRS]
    evidence = {"n_cap": own["pairs"], "n_quay_nguoc": own["flipped"], "n_lo_doi_chieu": len(refs)}
    if own["pairs"] < H4_MIN_PAIRS or not refs:
        return _unchecked(evidence, "thiếu cặp Cyclist-Car hoặc thiếu lô đối chiếu")
    ref = statistics.median(refs)
    evidence.update(ty_le=round(own["rate"], 3), median_ty_le_cac_lo_doi_chieu=round(ref, 3),
                    chenh=round(own["rate"] - ref, 3),
                    luu_y="chỉ là dấu hiệu, cần xác nhận bằng >= 2 lượt xem camera")
    flag = own["rate"] >= H4_RATE and own["rate"] - ref >= H4_DIFF
    return {"flag": flag, "type": "L-YAW" if flag else "L-NONE", "evidence": evidence}


def read_lot(path):
    """Boxes of one lot file. box_id is p<n>, the box's position in its frame, as prelabel.py push and to-csv use."""
    doc = json.loads(Path(path).read_text(encoding="utf-8"))
    boxes = []
    for frame, items in sorted(doc["frames"].items()):
        if re.fullmatch(r"s\d{2}f\d{2}", frame) is None:
            raise ValueError(f"{path}: tên frame không đúng dạng sSSfII: {frame}")
        for n, raw in enumerate(items, 1):
            box = {k: float(raw[src]) for k, src in
                   (("x", "x"), ("y", "y"), ("z", "z"), ("l", "length"), ("w", "width"), ("h", "height"))}
            box["yaw"] = float(raw["yaw"]) % math.tau
            if not all(map(math.isfinite, box.values())) or min(box["l"], box["w"], box["h"]) <= 0:
                raise ValueError(f"{path} frame {frame} hộp {n}: số không hữu hạn hoặc kích thước <= 0")
            if raw["label"] not in SIZES:
                raise ValueError(f"{path} frame {frame} hộp {n}: lớp lạ {raw['label']!r}")
            if math.hypot(box["x"], box["y"]) > MAX_RANGE:
                continue
            boxes.append(dict(box, frame=frame, label=raw["label"], score=raw.get("score"),
                              box_id=f"p{n}"))
    return boxes


def find_lots(data_dir, fixed_dir=None):
    lots = {}
    for lot_dir in sorted(Path(data_dir).glob("lo*"), key=lambda p: (len(p.name), p.name)):
        if re.fullmatch(r"lo\d+", lot_dir.name) and (lot_dir / "prelabel.json").is_file():
            fixed = Path(fixed_dir) / f"{lot_dir.name}_fixed.json" if fixed_dir else None
            lots[lot_dir.name] = (lot_dir, fixed if fixed and fixed.is_file() else lot_dir / "prelabel.json")
    if not lots:
        raise ValueError(f"{data_dir}: không thấy lo<n>/prelabel.json")
    return lots


def class_table(name, boxes):
    rows = []
    for cls in SIZES:
        group = [b for b in boxes if b["label"] == cls]
        if not group:
            continue
        med = {k: statistics.median(b[k] for b in group) for k in "lwh"}
        inside = sum(all(low <= b[k] <= high for k, (low, high) in zip("lwh", SIZES[cls])) for b in group)
        rows.append((name, cls, len(group), *(round(med[k], 2) for k in "lwh"),
                     round(inside / len(group), 2), round(statistics.median(base(b) for b in group), 2)))
    return rows


def run(lots):
    box_rules = [(n, f) for n, f in globals().items() if n.startswith("rule_") and callable(f)]
    lot_rules = [(n, f) for n, f in globals().items() if n.startswith("batch_rule_") and callable(f)]
    report, flags, table = [], [], []
    for name, (lot_dir, path) in lots.items():
        boxes = read_lot(path)
        ctx = LotContext(lot_dir, boxes)
        for box in boxes:
            for rule_name, rule in box_rules:
                flags.extend((name, box["frame"], box["box_id"], box["label"], code, rule_name)
                             for code in rule(box, ctx))
        entries = []
        for rule_name, rule in lot_rules:
            result = rule(boxes, ctx)
            if result.get("type") not in LOT_TYPES or not isinstance(result.get("evidence", {}), dict):
                raise ValueError(f"{rule_name} trả type ngoài {LOT_TYPES} hoặc evidence không phải dict")
            if result.get("flag"):
                entries.append({"lot": name, "flag": True, "type": result["type"],
                                "evidence": result.get("evidence", {}), "rule": rule_name})
        report.extend(entries or [{"lot": name, "flag": False, "type": "L-NONE", "evidence": {}}])
        table.extend(class_table(name, boxes))
    return report, flags, table


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("data", type=Path, help="thư mục chứa lo1 … lo6")
    parser.add_argument("--fixed", type=Path, help="thư mục có lo<n>_fixed.json để dùng thay prelabel.json")
    parser.add_argument("--out", type=Path, default=Path("batch_report.json"))
    parser.add_argument("--flags", type=Path, help="ghi cờ từng box ra CSV")
    args = parser.parse_args()
    try:
        report, flags, table = run(find_lots(args.data, args.fixed))
    except (OSError, ValueError, KeyError) as exc:
        parser.exit(2, f"{exc}\n")
    args.out.write_text(json.dumps(report, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    if args.flags:
        with args.flags.open("w", newline="", encoding="utf-8") as handle:
            writer = csv.writer(handle)
            writer.writerow(("lot", "frame", "box_id", "class", "code", "rule"))
            writer.writerows(flags)
    print("lot | class | n | l | w | h | trong_bang_4_3 | base")
    for row in table:
        print(" | ".join(map(str, row)))
    flagged = [f"{e['lot']}:{e['type']}" for e in report if e["flag"]]
    print(f"{len(flags)} cờ box, lô có cờ: {', '.join(flagged) or 'không'} -> {args.out}", file=sys.stderr)


if __name__ == "__main__":
    main()
