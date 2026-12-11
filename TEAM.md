# TEAM · Day 25

- Mã nhóm: 04n
- Lớp: K5-L23

Mỗi người có một mã vai `P1` … `P5`; dùng đúng mã này trong mọi nhật ký. T4 có 3 vòng, sau mỗi vòng lô chuyển sang người kế tiếp, nên mỗi lô qua 3 người. `lo1` … `lo6` trong bảng là 6 lô; số lô trong ô là lô bạn phụ trách ở vòng đó.

## Thành viên

Mỗi người một dòng. Giữ nguyên cột MSSV vì `labkit` đối chiếu cột này với tên tệp báo cáo cá nhân.

| MSSV | Họ và tên | Mã vai | Phần việc |
| --- | --- | --- | --- |
| 2A202603243 | Lưu Nhật Nam | P1 | Điều phối, đo mốc T1, kế hoạch và các mốc Git, tổng hợp báo cáo nhóm |
| 2A202603334 | Lê Hoàng Đức | P2 | PointPillars T1, script đo và sửa lô, máy chung giữ đủ 6 lô |
| 2A202604042 | Trần Hữu Thủy | P3 | Soi CVAT T1, theo dõi ngân sách, nhật ký và báo cáo lỗi model |
| 2A202603241 | Nguyễn Mạnh Quang | P4 | Kiểm tra T1, rút mẫu QC, tổng hợp quyết định 6 lô |

## Chia vòng

**Nhóm 3 người**

| Vòng | P1 | P2 | P3 |
| --- | --- | --- | --- |
| 1 · Đọc báo cáo script | lo1, lo2 | lo3, lo4 | lo5, lo6 |
| 2 · Mở box và sửa | lo5, lo6 | lo1, lo2 | lo3, lo4 |
| 3 · Xác minh sau sửa | lo3, lo4 | lo5, lo6 | lo1, lo2 |

**Nhóm 4 người**

| Vòng | P1 | P2 | P3 | P4 |
| --- | --- | --- | --- | --- |
| 1 · Đọc báo cáo script | lo1, lo2 | lo3, lo4 | lo5 | lo6 |
| 2 · Mở box và sửa | lo6 | lo1, lo2 | lo3, lo4 | lo5 |
| 3 · Xác minh sau sửa | lo5 | lo6 | lo1, lo2 | lo3, lo4 |

**Nhóm 5 người**

| Vòng | P1 | P2 | P3 | P4 | P5 |
| --- | --- | --- | --- | --- | --- |
| 1 · Đọc báo cáo script | lo1, lo2 | lo3 | lo4 | lo5 | lo6 |
| 2 · Mở box và sửa | lo6 | lo1, lo2 | lo3 | lo4 | lo5 |
| 3 · Xác minh sau sửa | lo5 | lo6 | lo1, lo2 | lo3 | lo4 |

| Vai trò | Thành viên |
| --- | --- |
| Phụ trách hướng dẫn: kế hoạch, mã lỗi, luật quyết định, nguyên nhân gốc | P1 · Lưu Nhật Nam |
| Phụ trách script: `batch_checks.py`, `fix_lot.py` | P2 · Lê Hoàng Đức |
| Phụ trách nhật ký: nhật ký mở box và sửa, ngân sách, báo cáo lỗi model, phiếu lỗi | P3 · Trần Hữu Thủy |
| Phụ trách QC: QC ≥ 60 box, `qc.csv`, `decision.md` | P4 · Nguyễn Mạnh Quang |
| Thành viên thứ 5: nhắc giờ, đổi vòng, tên tệp, slide | |

## Máy giữ task gốc

| Người giữ máy | Task gốc | Dữ liệu trên máy |
| --- | --- | --- |
| P1 · Nam | `lo1`, `lo2` | `lo1`, `lo2` |
| P2 · Đức | `lo3`, `lo4` | Đủ 6 lô để chạy script, gom bản sửa và rút mẫu QC |
| P3 · Thủy | `lo5` | `lo5` |
| P4 · Quang | `lo6` | `lo6` |

Làm lô nào thì ngồi máy giữ task của lô đó (xem [RULES](RULES.md)). Mỗi người ghi một quyết định mình đã đổi sau khi mở box, đưa vào slide 4.
