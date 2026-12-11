# Báo cáo lỗi model · Nhóm 04n

> **Tình trạng bằng chứng T5.** Báo cáo dùng kết quả T1, số liệu T3, bàn giao T4 và lượt rà của P4. `lo5` đã có phép sửa trong `fix_log.csv`. Với `lo3` và `lo4`, P4 không nhận được bản sửa từ vòng 2 nên chưa thể xác nhận sau sửa.

## 1. Tóm tắt

Ở T1, Nam rà 10 box đầu trên frame `s03f55`, giữ 4, sửa 3 và xóa 3. Khi rà hết frame, bản CVAT còn 13 trong số 38 box ban đầu trong phạm vi 50 m. Ở T3, script cảnh báo về kích thước Car ở `lo4`, lệch tâm Car ở `lo2` và `lo6`, cùng độ cao đáy Car ở `lo6`. P4 xóa 3 box Pedestrian không có người tương ứng ở `lo5`; `lo3` và `lo4` chưa có bản sửa để kiểm sau sửa.

## 2. Cờ tự động T3 theo class × khoảng cách × batch

Mỗi ô đếm số **box có ít nhất một cờ** trong bản pre-label gốc, tính theo khoảng cách ngang. Mỗi box chỉ tính một lần dù có nhiều cờ. Bảng chỉ liệt kê các cặp lô và class có cờ. Nguồn là `ket-qua/flags.csv` trên nhánh `LuuNam` tại commit `bb23800`, ghép với tọa độ tâm trong `data/lo<n>/prelabel.json` theo frame và box ID. Số 0 nghĩa là không có box bị gắn cờ trong khoảng đó.

| Batch | Class | < 15 m | 15–30 m | 30–50 m | Nguồn số |
|---|---|---:|---:|---:|---|
| lo1 | Car | 10 | 22 | 24 | T3 |
| lo1 | Cyclist | 7 | 23 | 8 | T3 |
| lo1 | Pedestrian | 0 | 2 | 4 | T3 |
| lo2 | Bus | 0 | 0 | 1 | T3 |
| lo2 | Car | 1 | 3 | 4 | T3 |
| lo2 | Cyclist | 0 | 5 | 4 | T3 |
| lo2 | Pedestrian | 1 | 0 | 1 | T3 |
| lo2 | Truck | 0 | 1 | 0 | T3 |
| lo3 | Car | 4 | 6 | 23 | T3 |
| lo3 | Cyclist | 4 | 5 | 6 | T3 |
| lo3 | Pedestrian | 0 | 1 | 2 | T3 |
| lo4 | Car | 17 | 24 | 24 | T3 |
| lo4 | Cyclist | 3 | 10 | 1 | T3 |
| lo4 | Pedestrian | 0 | 0 | 2 | T3 |
| lo5 | Car | 8 | 17 | 16 | T3 |
| lo5 | Cyclist | 3 | 9 | 6 | T3 |
| lo5 | Pedestrian | 2 | 3 | 2 | T3 |
| lo6 | Car | 29 | 32 | 32 | T3 |
| lo6 | Cyclist | 9 | 25 | 6 | T3 |
| lo6 | Pedestrian | 0 | 2 | 2 | T3 |

## 3. Nguyên nhân gốc

| Batch | Nguyên nhân (nhãn / model / cảm biến / quy trình) | Bằng chứng |
|---|---|---|
| lo1, lo3 | Chưa xác nhận lỗi Z cấp lô | Quy tắc dùng mốc đáy cố định gắn cờ `L-Z`. Ở `lo1`, đáy Cyclist cao hơn mốc cố định 0,377 m; so với mặt đất cục bộ, độ lệch trung vị là +0,209 m trên 67 box. Ở `lo3`, median Car base-ground là +0,049 m trên 130 box đủ đo, dưới ngưỡng H1 0,30 m. P4 xem thêm `s03f45:p23` (+0,097 m); chưa có căn cứ sửa Z cả lô. |
| lo2 | Chờ xác minh | Tâm box Car lệch 0,465 m so với tâm điểm LiDAR trên 61 box đủ điểm. Cần kiểm góc Top vì điểm LiDAR có thể tập trung ở phía xe đang được quan sát. |
| lo4 | Có dấu hiệu L-SIZE; chưa có bản sửa để xác minh | 135/135 box Car có ít nhất một chiều ngoài Bảng 4.3; median 3,54 × 1,49 × 1,27 m. P4 kiểm 3 mẫu Car, cả 3 thấp kích thước; median base-ground Car là +0,091 m trên 128 box đủ đo, dưới ngưỡng H1. Không áp dụng sửa Z. |
| lo5 | Chưa có cảnh báo cấp lô | Báo cáo T3 ghi `L-NONE` và vẫn có cờ trên 66 box riêng lẻ. |
| lo6 | Chờ xác minh | Đáy Car cao hơn mặt đất cục bộ 0,518 m theo trung vị trên 117 box. Độ lệch tâm ngang là 0,307 m trên 120 box. |

Nguồn số đo cấp lô là `batch_report.json` và `script_note.md` trên nhánh `LuuNam` tại commit `bb23800`.

**Ghi nhận T4.** [Nhật ký chung](audit_log.csv) có 26 lượt mở: 6 của P1, 8 của P2, 1 của P3 và 11 của P4; còn 14 lượt trong ngân sách 40. P2 ghi lỗi Z ở cả `lo3`, `lo4`; P4 đo ground cục bộ độc lập và thấy trung vị Car dưới ngưỡng H1 ở cả hai lô. P4 cũng rà 2 box `lo3` và 3 box `lo4`, ghi trong nhật ký.

Đối chiếu bản CVAT xuất ở `local/t4_lo3_latest.csv` và `local/t4_lo4_latest.csv` với pre-label: `lo3` 183/183 và `lo4` 170/170 box khớp, không có thay đổi. Nhánh `huuthuy` không có `lo3_fixed.json` hoặc `lo4_fixed.json`, và `fix_log.csv` không ghi phép sửa cho hai lô này. Vì vậy chưa có bản sau sửa để xác minh theo yêu cầu vòng 3. Các lượt P4 trên box khác không cho thấy lỗi Z lặp lại: `lo3/s03f45:p23` có base-ground +0,097 m; `lo3/s01f33:p4` là ứng viên E2 nhưng phép đo ground không ổn định. Ở `lo4`, P4 ghi kích thước Car thấp tại `s02f27:p19`, `s03f52:p13`, `s04f07:p2`; ghi nhận của P3 tại `s02f27:p19` nói chưa thấy xe, nên cần xem lại mẫu trên task có ảnh trước khi sửa cả lô.

| Phiếu | Vấn đề cần kiểm | Bằng chứng hiện có |
|---|---|---|
| [TK-01](tickets/TK-01.md) | Car lệch tâm ngang ở `lo2` | Số đo H3 và mẫu bàn giao của Nam |
| [TK-02](tickets/TK-02.md) | Car có kích thước thấp hơn khoảng tham chiếu ở `lo4` | Số đo H2, cờ E3 và danh sách mẫu Đức bàn giao |
| [TK-03](tickets/TK-03.md) | Đáy Car cao hơn mặt đất ở `lo6` | Số đo H1 và mẫu có cờ E2 |

## 4. So với Day 24

1. **Đáy box lệch mặt đất (E2).** Day 24, khi rà nhãn bàn giao L1, Thủy hạ đáy box #3698 từ −1,50 m xuống −1,86 m và cờ E2 biến mất theo lần chạy QC. Day 25, script Day 24 gắn 14 cờ E2 trên pre-label T1 của frame `s03f55`. Ở T3, `lo6` còn có cảnh báo độ cao đáy ở cấp lô. Nguồn Day 24 là `ket-qua/qc_gate_r2_L1_K1.md`. Nguồn Day 25 là `prelabel_report.md` và báo cáo T3.
2. **Bỏ sót Bus (E5).** Day 24, Thủy thấy một Bus cạnh trạm trên `cam08` ở frame `s03f32`, khoảng 30–36 m, bị thiếu box trong bản K2 và đã đánh dấu trên task review. Day 25, hai Bus trong bản v1 của `s03f55` tại khoảng 21,6 m và 32,5 m đều thiếu cặp ghép đạt IoU BEV 0,5 ở bản rà 10 box. Sau khi rà toàn frame và chỉnh box sang Bus, trường hợp ở 32,5 m đã ghép được với IoU 0,756. Trường hợp ở 21,6 m vẫn thiếu cặp đạt ngưỡng. Nguồn Day 24 là `ket-qua/qc5-thuy-s03f32.md`. Nguồn Day 25 là `prelabel_report.md`.

## 5. Chưa xem

- `lo3` và `lo4` chưa có bản sửa từ vòng 2; lượt P4 ghi nhận hiện trạng, không phải xác minh sau sửa. Cần bàn giao bản sửa và mở box khác sau khi sửa để hoàn tất vòng 3.
- `batch_report_sau_sua.json` phản ánh phép xóa 3 box Pedestrian ở `lo5`; không chứa sửa cho `lo3` hoặc `lo4`.
- T1 chỉ dùng một frame. Cần đối chiếu bằng mắt các lỗi thiếu box, sai class và sai đánh dấu che khuất ở những mẫu được chọn trong sáu lô.
