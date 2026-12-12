# Trần Hữu Thủy · 2A202604042 · P3

Nhóm 04n, lớp K5-L23. Tôi giữ task `lo5` trên CVAT (Task 53, Job 57), phụ trách gộp nhật ký T4 và tổng hợp báo cáo lỗi model T5.

## Phiếu cá nhân trước T7

| Phần | Kết luận của tôi | Bằng chứng | Cần xem thêm hoặc làm tiếp |
| --- | --- | --- | --- |
| T1 · Frame `s03f55` | Khi tính công rà hết frame, nhãn vẽ sẵn tốn 13,6 đơn vị công so với 13 đơn vị nếu vẽ lại. Kết quả này chỉ áp dụng cho frame đã chọn. | Theo báo cáo T1 của Nam, 10 box đầu có 4 giữ, 3 sửa, 3 xóa. Bản rà hết frame còn 13 box trong phạm vi 50 m. | Đo trên nhiều frame nếu cần kết luận về công sửa của model. |
| T4 · Vòng 1 · `lo5` | Script ghi `L-NONE` ở cấp lô. Tôi bàn giao cho Quang các mẫu có cờ E2 để kiểm nếu cần. | 66/182 box có ít nhất một cờ tự động. Ghi chú bàn giao có ba mẫu Car kèm frame và `pp_id`. | So đáy từng mẫu với mặt đường cục bộ nếu mở box. |
| T4 · Vòng 2 · `lo3`, `lo4` | Mẫu tôi mở ở `lo4` còn chưa xác minh. Hai mẫu Car Đức soi bổ sung bằng chứng cho lỗi kích thước của lô. | Tôi mở `s02f27/p19` (`pp_id=959`) trên bản pre-label gốc và chưa thấy xe. Nhật ký riêng của Đức ghi hai Car ở `s03f52` và `s04f07` nhỏ cả ba chiều. | Giữ kết quả mẫu của tôi ở trạng thái chưa xác minh. Dùng bằng chứng của Đức và số đo H2 khi tổng hợp T5. |
| T4 · Vòng 3 · `lo1`, `lo2` | Nhóm Release cả hai lô bằng pre-label gốc. Tôi chưa có lượt xác minh bản sửa cho hai lô này. | Bảng quyết định trên nhánh Nam ghi dùng bản gốc. Sáu dòng P1 ở hai lô còn thiếu kết quả quan sát. | Bổ sung nhận xét vào nhật ký nếu người soi còn ghi chép. |
| Cảnh báo của script tôi cho là có thể nhầm | Tôi chưa kết luận `L-Z` cho cả `lo1` từ mốc đáy cố định. | Cyclist lệch +0,377 m so với mốc cố định, còn trung vị so với mặt đất cục bộ là +0,209 m trên 67 box. | Dùng góc Side để đối chiếu đáy box với nền tại vị trí vật. |
| Box cần sửa sau khi xem kỹ | Tôi chưa có mẫu tự xác nhận cần sửa. Một ví dụ từ lượt soi của Quang là box Pedestrian `lo5/s01f18/p21` đã được xóa. | Box có cờ E3. Quang đối chiếu LiDAR và camera rồi ghi E6 vì không thấy người tương ứng. | Dùng hai box khác để xác minh bản sửa theo nhật ký vòng 3. |

**Điều tôi còn phân vân khi đối chiếu:** Số liệu H2 cho thấy kích thước Car ở `lo4` lệch rõ, nhưng ở mẫu `s02f27/p19` tôi chưa thấy xe. Tôi ghi riêng điều quan sát được ở mẫu đó và dùng hai mẫu có xe do Đức ghi nhận để tổng hợp lỗi kích thước. Phần đối chiếu với đáp án Coach ở T7 còn chờ ghi nhận.

Nguồn: [Báo cáo T1](../../ket-qua/prelabel_report.md), [bàn giao lo5](../../docs/lab/ban-giao-thuy-quang-lo5.md), [báo cáo T5](../../ket-qua/model_defect_report.md) và bộ nhật ký, QC, quyết định trên nhánh `LuuNam` tại commit `cc9f68b`.

## Exit ticket

1. **Lỗi cả lô và lỗi một box khác nhau thế nào?** Lỗi cả lô là cùng kiểu sai lệch lặp trên nhiều box trong một lô hoặc một class. Ví dụ `L-SIZE` ở `lo4`: 135/135 box Car có ít nhất một chiều ngoài khoảng tham chiếu, kích thước trung vị 3,54 × 1,49 × 1,27 m. Lỗi một box áp vào đối tượng cụ thể, như E6 ở một box Pedestrian không có người tương ứng.
2. **Khi nào giữ hoặc hoàn tác phép sửa?** Ở `lo5`, sau khi bỏ 3 box Pedestrian đã xác nhận E6, số box Pedestrian giảm từ 10 xuống 7 và số cờ E3 của class này từ 3 xuống 0. Nam kiểm hai box khác trên bản sửa, `s01f18/p1` và `s04f13/p5`, cả hai đều OK. Tôi giữ phép sửa khi số liệu cải thiện và mẫu độc lập vẫn đạt. Nếu kiểm lại thấy phép sửa làm xấu nhãn hoặc xóa vật thể có thật, tôi hoàn tác và ghi lý do vào nhật ký.
3. **Nếu lô sau sửa chỉ còn 7 box đủ điều kiện QC thì sao?** QC cả 7 box, chọn **Hold** và ghi lý do thiếu mẫu trong `decision.md` cùng `qc_shortfall` trong `diagnosis.json`.
