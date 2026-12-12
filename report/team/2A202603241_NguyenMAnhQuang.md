# Nguyễn Mạnh Quang · 2A202603241 · P4

Nhóm 04n, lớp K5-L23. Tôi phụ trách kiểm tra kết quả T1, rút mẫu QC và tổng hợp quyết định cho sáu lô. Ở T4, theo phân công nhóm bốn người, tôi nhận `lo6` ở vòng 1, `lo5` ở vòng 2, và `lo3`–`lo4` ở vòng 3. Bằng chứng dưới đây nằm trong [nhật ký audit](../../ket-qua/audit_log.csv), [nhật ký sửa](../../ket-qua/fix_log.csv), [QC](../../ket-qua/qc.csv), [quyết định](../../ket-qua/decision.md) và [diagnosis](../../ket-qua/diagnosis.json).

## Phiếu cá nhân trước T7

| Phần | Kết luận của tôi | Dấu hiệu tôi nhìn thấy | Cần xem thêm gì, làm gì tiếp |
| --- | --- | --- | --- |
| T1 · Frame `s03f55` | Pre-label giảm công so với vẽ lại nếu lấy bản v1 làm đích, nhưng một lượt rà 10 box chưa đủ xác nhận cả frame. | Báo cáo T1 ghi 38 box pre-label; so với v1, công sửa 12,1 đơn vị so với 13 đơn vị vẽ lại. Bản mốc 10 box còn thiếu cặp ghép cho hai Bus. | Rà hết frame và đối chiếu các box đổi class, box thiếu; kết quả rà toàn frame có trong `prelabel_report.md`. |
| T4 · Vòng 1 · `lo6` | Có dấu hiệu lỗi độ cao Car cấp lô; chưa nên sửa đồng loạt chỉ từ cờ script. | H1 đo base-ground trung vị +0,518 m trên 117 Car; QC có E2 ở 6/10 box. Các mẫu Car thật có đáy cao khoảng 0,43–0,59 m, một mẫu lên 1,51 m. | Đối chiếu Side/BEV trên nhiều frame và kiểm lại sau sửa. Chưa có bản sửa được bàn giao, nên giữ Rework theo quyết định nhóm. |
| T4 · Vòng 2 · `lo5` | Ba box Pedestrian là box ma; xóa cả ba là phép sửa có căn cứ. | Camera và LiDAR không cho thấy người tương ứng ở `s01f18:p21`, `s02f33:p4`, `s05f19:p7`. Sau sửa, số Pedestrian có E3 giảm từ 3 xuống 0. | Chạy lại kiểm tra và QC sau sửa; kiểm box khác để xem có lỗi lặp cấp lô không. |
| T4 · Vòng 3 · `lo3`, `lo4` | Chưa có bản sửa vòng 2 để xác minh sau sửa. `lo4` vẫn có dấu hiệu L-SIZE; cảnh báo L-Z của script chưa được xác nhận bằng mặt đất cục bộ. | `lo3` Car base-ground +0,049 m (n=130), dưới ngưỡng H1. `lo4` có 135/135 Car ngoài khoảng kích thước, trung vị 3,54 × 1,49 × 1,27 m. Các bản xuất kiểm tra khớp hoàn toàn với pre-label. | Bàn giao bản sửa nếu có; sau đó kiểm box khác mẫu và chạy lại batch checks. Không ghi kết quả kiểm hiện trạng thành xác minh sau sửa. |
| Một cảnh báo script tôi cho là nhầm | Cờ `L-Z` ở `lo3` là cảnh báo dễ nhầm. | Đáy Car so với mặt đất cục bộ chỉ +0,049 m trên 130 box; ngưỡng H1 là 0,30 m. | Nếu cần kết luận cuối, kiểm thêm box ở các frame khác và góc Side. |
| Một box định giữ nhưng xem kỹ lại phải sửa | `lo5/s02f33:p4` (Pedestrian) cần xóa. | Đối chiếu ảnh camera và LiDAR không thấy người tương ứng; ghi E6 mức chính trong audit. | Đã xóa cùng hai box Pedestrian khác, rồi xác minh E3 từ 3 box còn 0 bằng batch checks. |

Sau khi đối chiếu, tôi giữ quyết định Rework cho `lo4` và `lo6`: lỗi cấp lô còn bằng chứng và chưa có phép sửa được xác minh. Tôi giữ Release cho `lo5`: ba box ma đã xóa, còn E6 sau QC không lặp thành lỗi riêng lô và xuất hiện ở các lô dùng chung model. Với `lo3`, các cờ độ cao không đủ căn cứ để quy lỗi Z cho lô.

## Exit ticket

1. **Lỗi cả lô khác lỗi một box:** lỗi một box là lỗi cục bộ, còn lỗi cả lô lặp trên nhiều box cùng class và cần phép đo cấp lô để xác nhận. Ví dụ `L-Z` ở `lo6`: H1 đo đáy Car cao hơn mặt đất cục bộ trung vị **0,518 m trên 117 box**, cao hơn đối chiếu **0,439 m**; QC cũng thấy E2 ở **6/10** box. Có thể kiểm các số này trong `script_note.md`, `qc.csv` và `decision.md`.
2. **Giữ hay hoàn tác sau sửa:** tôi giữ phép xóa ba Pedestrian ở `lo5`. Trước sửa có **10 Pedestrian, trong đó 3 box E3**; sau sửa còn **7 Pedestrian và 0 E3**. Tôi xác minh bằng cách đối chiếu camera/LiDAR trên ba box bị xóa và chạy lại `batch_checks.py` với `--fixed ket-qua`; phép sửa cùng kết quả được ghi trong `fix_log.csv` và `batch_report_sau_sua.json`. QC sau sửa còn E6 **3/9**, cùng kiểu box ma xuất hiện ở các lô khác dùng chung model, nên không quy thành lỗi cả lô riêng của `lo5`.
3. **Chỉ còn 7 box đủ điều kiện QC:** chọn **Hold** vì mẫu quá nhỏ để kết luận chắc chắn; ghi lý do và số mẫu trong `diagnosis.json`, đồng thời nêu quyết định trong `decision.md`. Nếu quyết định cuối là Hold, cần điền `root_cause` theo yêu cầu nộp bài.
