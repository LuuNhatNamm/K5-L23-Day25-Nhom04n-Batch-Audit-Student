# Lưu Nhật Nam · 2A202603243 · P1

Nhóm 04n, lớp K5-L23. Phần việc là chọn frame và tổng hợp T1, lập kế hoạch T2, điều phối bàn giao, cùng nhóm soát quyết định và hồ sơ nộp.

## Phiếu cá nhân trước T7

| Phần | Kết luận hiện tại | Bằng chứng | Cần làm tiếp |
| --- | --- | --- | --- |
| T1 · Frame `s03f55` | Đã rà 10 box và lưu riêng bản mốc, sau đó rà hết frame. | Công còn lại để khớp Day 24 v1 giảm từ 12,1 xuống 11,2 ở bản mốc và còn 4,3 ở bản toàn frame. [Báo cáo T1](../../ket-qua/prelabel_report.md) | Dùng bản mốc 10 box cho kết quả chính T1. |
| T2 · Kế hoạch | Đã kiểm đếm đủ 6 lô và lập 4 giả thuyết với dự toán 40 lượt soi. | Car và Cyclist có ở cả 6 lô. Truck và Bus chỉ có trong `lo2`. | Đối chiếu số lượt T1 với nhật ký đã khóa trước khi nộp. |
| T4 · Vòng 1 · `lo1`, `lo2` | Đã đọc báo cáo T3 và đưa ghi chú bàn giao cho P2 lên GitHub. | `lo1` có cờ `L-Z` cần kiểm mặt đất. `lo2` có cờ `L-XY` ở Car, độ lệch 0,465 m trên 61 box. [Ghi chú bàn giao](../../docs/lab/ban-giao-nam-duc-lo1-lo2.md) | Nhật ký đã khóa ghi 3 lượt mở mỗi lô. Cả 6 dòng còn trống mã kết quả quan sát. |
| T4 · Vòng 2 · `lo6` | Đã chạy thử hạ 128 box Car 0,518 m theo trục Z. Bản thử ở máy local. | Trung vị đáy trừ mặt đất trên 117 Car từ +0,518 m về gần 0 m. Cờ E2 ở Car giảm từ 91 xuống 38. H3 giảm từ 0,307 xuống 0,242 m. | Bản thử chưa được xác minh trong CVAT. Tôi đồng ý với P4 giữ Rework, dùng bản gốc có 6/10 box QC ghi E2. [Quyết định của nhóm](../../ket-qua/decision.md) |
| T4 · Vòng 3 · `lo5` | Xác minh hai Car trên bản sửa của P4, cả hai `OK`. | `s01f18/p1` (`pp_id=316`) và `s04f13/p5` (`pp_id=11`) đã ghi ở [nhật ký chung](../../ket-qua/audit_log.csv). Bản sửa giữ đủ 6 frame, chỉ xóa 3 Pedestrian, từ 182 còn 179 box. Cờ E3 giảm từ 3 xuống 0. | Giữ bản sửa đã xác minh. |

Khi đối chiếu nội bộ, tôi còn phân vân về cảnh báo `L-Z` của starter ở `lo1`. Trung vị đáy Cyclist lệch +0,377 m so với mốc cố định, còn trung vị so với nền cục bộ là +0,209 m trên 67 box. Tôi sẽ ưu tiên góc Side ở nhiều frame nếu cần xác minh cờ này. Trong T1, tôi đã xóa Cyclist `s03f55/p10` khi rà dù script bỏ qua box đó. Hồ sơ hiện chưa có đáp án T7 để đối chiếu. [Ghi chú T3](../../ket-qua/script_note.md) · [Báo cáo T1](../../ket-qua/prelabel_report.md)

## Exit ticket

1. **Lỗi cả lô khác lỗi một box thế nào?** Lỗi cả lô có cùng dạng sai lệch lặp lại trên nhiều box. Tôi chọn `L-Z` ở `lo6` làm ví dụ. H1 đo đáy cao hơn mặt đất cục bộ trung vị +0,518 m trên 117 Car, hơn trung vị đối chiếu 0,439 m. QC cũng thấy E2 ở 6/10 box. Với lỗi một box, tôi xét từng đối tượng, như E6 ở Pedestrian `lo5/s01f18/p21`. [Ghi chú T3](../../ket-qua/script_note.md) · [QC](../../ket-qua/qc.csv) · [Nhật ký sửa](../../ket-qua/fix_log.csv)
2. **Sau khi sửa, khi nào giữ hoặc hoàn tác?** Tôi giữ bản sửa `lo5` vì số cờ E3 ở Pedestrian giảm từ 3 xuống 0 sau khi xóa ba box đã xác nhận E6. Tôi mở hai box khác trên bản sửa, `s01f18/p1` và `s04f13/p5`, và ghi OK cho cả hai. Nếu kiểm lại thấy mất vật có thật hoặc box ngoài phạm vi sửa bị ảnh hưởng, tôi sẽ hoàn tác và ghi lý do vào nhật ký sửa. [Nhật ký sửa](../../ket-qua/fix_log.csv) · [Nhật ký rà](../../ket-qua/audit_log.csv)
3. **Nếu sau sửa chỉ còn 7 box đủ điều kiện QC thì sao?** Tôi sẽ rà cả 7 box và giữ **Hold** đến lúc nộp, kể cả khi bù mẫu từ các lô khác để đủ 60. Tôi sẽ ghi số mẫu và lý do thiếu trong trường `qc_shortfall` của `diagnosis.json`, đồng thời ghi quyết định và lý do vào `decision.md`. [Quy tắc QC của lab](../../ngay-25/lab-25.md#t6--qc-và-quyết-định-17101725)
