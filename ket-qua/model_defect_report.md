# Báo cáo lỗi model · Nhóm 04n

> **Tình trạng bằng chứng T5.** Báo cáo dùng kết quả T1, số liệu T3, nhật ký T4, báo cáo sau sửa và ghi nhận Day 24. Bản cuối đang dùng gồm bản sửa `lo5` và bản gốc của các lô còn lại.

## 1. Tóm tắt

Ở T1, Nam rà 10 box đầu trên frame `s03f55`, giữ 4, sửa 3 và xóa 3. Khi rà hết frame, bản CVAT còn 13 trong số 38 box ban đầu trong phạm vi 50 m. Ở T3, script cảnh báo rõ về kích thước Car ở `lo4`, lệch tâm Car ở `lo2` và `lo6`, cùng độ cao đáy Car ở `lo6`. Ở T4, nhóm xóa ba box Pedestrian ma ở `lo5` và kiểm lại hai box Car khác, cả hai đều OK. Nhóm chọn Release cho `lo1`, `lo2`, `lo3`, `lo5` và Rework cho `lo4` (sai kích thước Car), `lo6` (đáy Car quá cao).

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

## 3. Nguyên nhân gốc và kết quả sau sửa

| Batch | Nguyên nhân (nhãn / model / cảm biến / quy trình) | Bằng chứng |
|---|---|---|
| lo1, lo3 | model (theo chẩn đoán nhóm) | QC ghi box ma E6 ở 7/10 mẫu `lo1` và 5/11 mẫu `lo3`. Nhóm ghi nhận đây là lỗi chung của model và Release cả hai lô. |
| lo2 | model (theo chẩn đoán nhóm) | H3 đo lệch tâm ngang 0,465 m trên 61 Car. Nhóm Release bản gốc vì H3 cũng phát hiện hiện tượng này ở `lo6` dùng cùng model. |
| lo4 | model (theo chẩn đoán nhóm) | 135/135 Car có chiều ngoài khoảng tham chiếu. Trung vị kích thước là 3,54 × 1,49 × 1,27 m. Hai mẫu P2 ghi nhỏ cả ba chiều. Nhóm chọn Rework. |
| lo5 | model (theo chẩn đoán nhóm) | Nhóm xóa 3 box Pedestrian ma. Cờ E3 giảm từ 3 xuống 0. Hai mẫu vòng 3 đạt và nhóm Release bản sửa. |
| lo6 | model (theo chẩn đoán nhóm) | Đáy Car cao hơn mặt đất cục bộ 0,518 m theo trung vị trên 117 box. QC ghi E2 ở 6/10 mẫu của lô. Nhóm chọn Rework. |

Nguồn kết quả T4–T6 là `audit_log.csv`, `fix_log.csv`, `batch_report_sau_sua.json`, `qc.csv`, `diagnosis.json` và `decision.md` trên nhánh `LuuNam` tại commit `cc9f68b`. Nhóm quy các lỗi ghi trong bảng quyết định về model. Phép lọc ba box ở `lo5` sửa bộ nhãn bàn giao cho lô này. QC vẫn ghi E6 ở 3/9 box của `lo5` và 7/10 box của `lo1`, 5/11 box của `lo3`. Nhóm Release các lô này theo quy tắc lỗi chung của model.

Nguồn số đo cấp lô là `batch_report.json` và `script_note.md` trên nhánh `LuuNam` tại commit `bb23800`.

**Ghi nhận T4.** Nhật ký chung trên nhánh Nam có 28 lượt mở, gồm 8 của P1, 8 của P2, 1 của P3 và 11 của P4. Sáu dòng của P1 ở `lo1`, `lo2` ghi đã mở và còn chờ kết quả quan sát. P2 ghi nhận hai box Car ở `lo4` nhỏ cả ba chiều tại `s03f52` (ID 75 trong log P2) và `s04f07` (ID 106). Ở `lo5`, P4 xóa 3 Pedestrian sau khi xác nhận E6, cờ E3 giảm từ 3 xuống 0. P1 xác minh hai Car khác ở vòng 3 và ghi cả hai `OK`.

Thủy mở mẫu `lo4 / s02f27 / p19` (`pp_id=959`) trên CVAT local từ bản pre-label gốc và báo chưa thấy xe. Mẫu này còn chờ xác minh, nên cần kiểm các mẫu Car khác để đánh giá cảnh báo kích thước.

| Phiếu | Vấn đề cần kiểm | Bằng chứng hiện có |
|---|---|---|
| [TK-01](tickets/TK-01.md) | Car lệch tâm ngang ở `lo2` | Số đo H3 và mẫu bàn giao của Nam |
| [TK-02](tickets/TK-02.md) | Car có kích thước thấp hơn khoảng tham chiếu ở `lo4` | Số đo H2, cờ E3 và danh sách mẫu Đức bàn giao |
| [TK-03](tickets/TK-03.md) | Đáy Car cao hơn mặt đất ở `lo6` | Số đo H1 và mẫu có cờ E2 |

## 4. So với Day 24

1. **Đáy box lệch mặt đất (E2).** Day 24, khi rà nhãn bàn giao L1, Thủy hạ đáy box #3698 từ −1,50 m xuống −1,86 m và cờ E2 biến mất theo lần chạy QC. Day 25, script Day 24 gắn 14 cờ E2 trên pre-label T1 của frame `s03f55`. Ở T3, `lo6` còn có cảnh báo độ cao đáy ở cấp lô. Nguồn Day 24 là `ket-qua/qc_gate_r2_L1_K1.md`. Nguồn Day 25 là `prelabel_report.md` và báo cáo T3.
2. **Bỏ sót Bus (E5).** Day 24, Thủy thấy một Bus cạnh trạm trên `cam08` ở frame `s03f32`, khoảng 30–36 m, bị thiếu box trong bản K2 và đã đánh dấu trên task review. Day 25, hai Bus trong bản v1 của `s03f55` tại khoảng 21,6 m và 32,5 m đều thiếu cặp ghép đạt IoU BEV 0,5 ở bản rà 10 box. Sau khi rà toàn frame và chỉnh box sang Bus, trường hợp ở 32,5 m đã ghép được với IoU 0,756. Trường hợp ở 21,6 m vẫn thiếu cặp đạt ngưỡng. Nguồn Day 24 là `ket-qua/qc5-thuy-s03f32.md`. Nguồn Day 25 là `prelabel_report.md`.

## 5. Chưa xem

- Chưa có lượt soi T4 cho `lo6` trong nhật ký chung. Báo cáo sau sửa đang tính trên bản gốc của `lo6`, nên tiếp tục ghi nhận các cờ `L-Z` và `L-XY` ở lô này.
- Nhật ký sửa đang ghi phép bỏ 3 box ở `lo5`. Mẫu QC của `lo5` còn 3/9 box có E6. Bảng quyết định ghi nhận lý do Release của nhóm.
- T1 chỉ dùng một frame. Cần đối chiếu bằng mắt các lỗi thiếu box, sai class và sai đánh dấu che khuất ở những mẫu được chọn trong sáu lô.
