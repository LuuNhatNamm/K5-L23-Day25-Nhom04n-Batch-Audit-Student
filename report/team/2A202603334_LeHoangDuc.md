# Báo cáo cá nhân · Day 25 Batch Audit

| | |
|---|---|
| Họ tên | Lê Hoàng Đức |
| MSSV | 2A202603334 |
| Nhóm | 04n |
| Vai | P2 · Script và máy chung |
| Repo | https://github.com/LuuNhatNamm/K5-L23-Day25-Nhom04n-Batch-Audit-Student |



## 1. Việc được giao

Máy của mình giữ dữ liệu đủ 6 lô để chạy script và rút mẫu QC, và giữ task gốc của `lo3`, `lo4`. Mình phụ trách T1 (tạo pre-label và task cho frame đo mốc), T2 (đếm box theo class gửi Nam), T3 (viết các quy tắc đo cả lô trong `src/batch_checks.py`), rồi tham gia ba vòng T4 và T6 theo phân công của nhóm.

## 2. Chuẩn bị và setup

- Cài requirements, tải `d25-lots.enc` và mở gói đủ 6 lô vào thư mục `data/`.
- `check_setup.py --data data` báo sẵn sàng.
- Tạo pre-label cho `lo3`, `lo4` bằng `scripts/prelabel.py create`, ra **task 21** và **task 22** trên CVAT local. Pre-label có nhiều chỗ sai rõ ngay khi lướt qua, mình không sửa lúc đó để không làm sai số đo T3 và không tốn lượt trong ngân sách 40.
- ID task/job đã ghi lại để bàn giao ở T4.

## 3. T1 · Đo mốc đối chiếu

Frame T1: `s03f55` (Nam chọn).

| Cấu hình pre-label | Số box | Car | Cyclist | Pedestrian |
|---|---:|---:|---:|---:|
| Gốc của model | 38 | 25 | 12 | 1 |
| `best_config.json` của Day 14 | 18 | 11 | 7 | 0 |

- Lần đầu mình chạy `pp_prelabel.py` với cấu hình gốc và dựng task 38 box. Sau khi nhóm quyết định dùng `best_config` của Day 14, mình chạy lại với cấu hình đó và dựng lại task. **Task 24** là task T1 chính thức (18 box). Task 38 box bỏ không dùng.
- Xuất `local/t1_pre.csv` (18 hộp, 1 frame) và gửi Thủy, Quang cùng ID task để sửa 10 box đầu và chạy ba phép `cost`.
- Số lượt mở box thuộc 6 lô trong T1: 3

## 4. T2 · Số lượng theo lô

Từ `check_setup.py --data data --counts` (mỗi lô 6 frame, tổng 1092 box):

| Lô | Car | Cyclist | Pedestrian | Truck | Bus | Tổng |
|---|---:|---:|---:|---:|---:|---:|
| lo1 | 142 | 69 | 9 | 0 | 0 | 220 |
| lo2 | 82 | 34 | 14 | 11 | 4 | 145 |
| lo3 | 138 | 38 | 7 | 0 | 0 | 183 |
| lo4 | 135 | 30 | 5 | 0 | 0 | 170 |
| lo5 | 123 | 49 | 10 | 0 | 0 | 182 |
| lo6 | 128 | 59 | 5 | 0 | 0 | 192 |

Mình gửi bảng này cho Nam để chốt giả thuyết và ngân sách trong `audit_plan.md`. Truck và Bus chỉ có ở `lo2`, nên giả thuyết so sánh liên lô dùng Car và Cyclist. Pedestrian rất ít (5 đến 14 box mỗi lô) nên khó kết luận theo class này.

## 5. T3 · Script đo cả lô

Mình bổ sung bốn quy tắc lô trong `src/batch_checks.py`, ngưỡng lấy từ `audit_plan.md` của Nam. Mỗi quy tắc so lô đang xét với trung vị của 5 lô còn lại, và ghi `chua_kiem_duoc` kèm cỡ mẫu khi thiếu mẫu hoặc thiếu lô đối chiếu.

| Quy tắc | Giả thuyết | Điều kiện cờ |
|---|---|---|
| `batch_rule_h1_ground` | H1 · L-Z ở Car | ≥ 8 Car đo được mặt đất, \|trung vị đáy − mặt đất\| ≥ 0,30 m và chênh với các lô đối chiếu ≥ 0,20 m |
| `batch_rule_h2_size` | H2 · L-SIZE ở Car | ≥ 8 Car, trung vị một chiều ngoài Bảng 4.3, tỉ lệ box ngoài bảng ≥ 60% và hơn các lô đối chiếu ≥ 25 điểm phần trăm |
| `batch_rule_h3_center` | H3 · L-XY ở Car | ≥ 8 Car có ≥ 5 điểm LiDAR, độ lớn vector trung vị lệch tâm ≥ 0,30 m và hơn các lô đối chiếu ≥ 0,15 m |
| `batch_rule_h4_yaw` | H4 · L-YAW ở Cyclist | ≥ 6 cặp Cyclist–Car trong 8 m, tỉ lệ lệch yaw > 135° ≥ 60% và hơn các lô đối chiếu ≥ 25 điểm phần trăm |

Các thay đổi ngoài hàm batch_rule_* trong phiên bản cuối:

Hàm run() và LotContext: kế hoạch yêu cầu so sánh liên lô, nhưng hàm quy tắc lô chỉ nhận một lô. Mình sửa run() để đọc đủ 6 lô trước, rồi gán các lô còn lại vào ctx.peers của từng lô (thêm hai thuộc tính peers và _stats trong LotContext). Các quy tắc box và định dạng đầu ra giữ nguyên.
Hàm mẫu batch_rule_base của starter được giữ nguyên. Hàm này vẫn chạy cùng H1 và có thể tạo thêm cờ L-Z theo ngưỡng tạm 0,25 m so với REF_BASE. Trong batch_report.json, mỗi cờ có trường rule ghi hàm nào sinh ra: cờ L-Z từ batch_rule_h1_ground là bằng chứng của H1, cờ từ batch_rule_base chỉ là bằng chứng phụ. [ĐIỀN: có cờ nào từ batch_rule_base không, ở lô nào]
Docstring đầu file cập nhật mô tả cách so liên lô.

Kết quả `batch_report.json` (trước khi sửa):

| Lô | Cờ cả lô (hàm sinh cờ) | Bằng chứng chính |
|---|---|---|
| lo1 | L-Z (`batch_rule_base`, chỉ là bằng chứng phụ) | Cyclist trung vị đáy −1,183 so với tham chiếu −1,56 (n=69); Pedestrian −1,14 so với −1,46 (n=9). Car −1,627 (n=141) chưa vượt ngưỡng tạm. H1–H4 không cờ |
| lo2 | **L-XY** (`batch_rule_h3_center`) | n=61 Car đủ điểm; vector trung vị dx 0,461, dy 0,060, độ lớn **0,465 m** so với trung vị các lô đối chiếu 0,103 m, chênh **0,362 m** |
| lo3 | L-Z (`batch_rule_base`, chỉ là bằng chứng phụ) | Chỉ Pedestrian lệch: −1,73 so với −1,46 (n=7). Car −1,719 (n=138) và Cyclist −1,546 (n=38) gần tham chiếu. H1–H4 không cờ |
| lo4 | **L-SIZE** (`batch_rule_h2_size`) và L-Z (`batch_rule_base`, phụ) | Car (n=135) trung vị dài/rộng/cao **3,54 / 1,49 / 1,27 m**, cả ba dưới cận dưới Bảng 4.3 (3,8 / 1,7 / 1,4); **100%** box Car ngoài bảng so với trung vị các lô đối chiếu 42,6%, chênh **0,574**. Cờ L-Z phụ do Cyclist −1,139 so với −1,56 (n=30) |
| lo5 | Không cờ (L-NONE) | Không có hàm nào vượt ngưỡng |
| lo6 | **L-Z** (`batch_rule_h1_ground`), **L-XY** (`batch_rule_h3_center`) và L-Z (`batch_rule_base`, phụ) | H1: 117 Car đo được mặt đất, trung vị (đáy − mặt đất) **0,518 m** so với 0,079 m của các lô đối chiếu, chênh **0,439 m**. Trung vị đáy Car −1,23 so với tham chiếu −1,74; Cyclist −0,89 và Pedestrian −0,852 cũng cao hơn tham chiếu. H3: độ lớn 0,307 m (dx 0,291, dy 0,097) so với 0,103 m, chênh 0,204 m, chỉ vượt ngưỡng 0,30/0,15 một chút |
 
Tóm tắt theo giả thuyết: **H1** có cờ ở `lo6`; **H2** có cờ ở `lo4`; **H3** có cờ ở `lo2` và `lo6` (ở `lo6` sát ngưỡng); **H4** không có cờ ở lô nào; `lo5` không có cờ nào. Báo cáo chỉ ghi `evidence` đầy đủ cho các lô có cờ, nên với H4 mình không phân biệt được "đã kiểm, không vượt ngưỡng" và "chưa kiểm được vì thiếu mẫu" từ file này.
 
Số `n` trong script có thể nhỏ hơn số ở T2 vì script bỏ box xa hơn 50 m (`MAX_RANGE`): ví dụ `lo1` có 141 Car so với 142 ở T2, các lô còn lại khớp.
 

## 6. T4 · Ba vòng mở box, sửa và xác minh

| Lô | Vòng 1 (đọc báo cáo) | Vòng 2 (mở box, sửa) | Vòng 3 (xác minh) |
|---|---|---|---|
| lo1 | không| 3 lượt mở | không |
| lo2 | không | 3 lượt mở | không |
| lo3 | có | không | không |
| lo4 | có | không | không |
| lo5 | không | không | có |
| lo6 | không | không | có |

- Tổng số lượt mình mở box (dòng `opened=Y` mã `P2`): 6 trên tổng ngân sách 40 của nhóm.
- Phép sửa cả lô mình đã làm (nếu có), tham số và chỉ số trước/sau: 0
- Bản sửa bị hoàn tác vì xấu hơn (nếu có): 
- Chỗ cần xác nhận bằng camera (dấu hiệu Cyclist quay ngược, ít nhất 2 lượt xem): 



## 7. Khó khăn gặp phải

- Dựng task cho frame T1: công cụ `vf_cvat.py` không có lệnh tạo task một frame bất kỳ, nên mình mượn lệnh `prelabel` của repo Day 14 với một student ID riêng để tạo task một frame có sẵn box pre-label.
- Đổi cấu hình giữa chừng: nhóm chuyển sang `best_config.json` sau khi mình đã dựng task 38 box, nên phải xuất lại `t1_pre.csv` và dựng lại task, rồi báo cả nhóm bỏ task cũ.

#8. Exit ticket: 

1. Lỗi cả lô và lỗi một box khác nhau thế nào?
Lỗi cả lô là lệch có hệ thống của một class trong một lô, khác rõ so với các lô còn lại (ví dụ lo6 đáy Car cao hơn mặt đất 0,518 m so với 0,079 m), và sửa bằng một tham số chung. Lỗi một box là lỗi lẻ (mã E1–E8), phải sửa hoặc xóa từng box.

2. Khi nào giữ hoặc hoàn tác phép sửa?
Giữ khi chỉ số đo trước và sau tốt lên và ít nhất 2 box khác xác minh đúng. Hoàn tác khi chỉ số hoặc quan sát xấu đi, và phải làm trước khi rút QC. Ở `lo5`, P4 xóa 3 box Pedestrian được xác nhận là box ma (E6). Số box Pedestrian giảm từ 10 xuống 7, số cờ E3 của class này giảm từ 3 xuống 0. P1 kiểm hai box Car khác trên bản sửa, `s01f18/p1` và `s04f13/p5`, cả hai đều OK. [Nhật ký sửa](../../ket-qua/fix_log.csv) · [Nhật ký xác minh](../../ket-qua/audit_log.csv)

3. Lô sau sửa chỉ còn 7 box đủ điều kiện QC thì sao?
Xem hết 7 box, chọn Hold và ghi qc_shortfall trong diagnosis.json, kèm root_cause. Mẫu thiếu được bù từ lô khác cho đủ 60 box.



