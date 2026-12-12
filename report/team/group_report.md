# Báo cáo nhóm Day 25 · Nhóm 04n

Lớp K5-L23 · L3 Day25. Nhóm rà sáu lô pre-label và khóa kết quả T1–T6 ở `lock-d25`. Bộ kết quả có **4 Release, 2 Rework**. Nhóm giữ bản sửa cho `lo5` sau khi xác minh hai box khác và giữ Rework cho `lo4`, `lo6` vì sai lệch riêng từng lô vẫn còn trên bản gốc. [Phân công](../../TEAM.md) · [Quyết định đã khóa](../../ket-qua/decision.md)

| Vai | Thành viên | Đầu việc chính |
| --- | --- | --- |
| P1 | Lưu Nhật Nam · 2A202603243 | Chọn và rà frame T1, lập kế hoạch T2, bàn giao T4, xác minh hai box `lo5`, tổng hợp hồ sơ. [Báo cáo P1](2A202603243_LuuNhatNam.md) |
| P2 | Lê Hoàng Đức · 2A202603334 | Phụ trách script H1–H4, chạy báo cáo sáu lô và bàn giao kết quả T3. [Báo cáo P2](2A202603334_LeHoangDuc.md) |
| P3 | Trần Hữu Thủy · 2A202604042 | Theo dõi ngân sách T4, tổng hợp báo cáo lỗi model và ba phiếu lỗi T5. [Báo cáo P3](2A202604042_TranHuuThuy.md) |
| P4 | Nguyễn Mạnh Quang · 2A202603241 | Sửa `lo5`, rút mẫu và tổng hợp QC, lập bảng quyết định T6. [Báo cáo P4](2A202603241_NguyenMAnhQuang.md) |

## Mốc đối chiếu và ngân sách

Báo cáo T1 tại `lock-d25` dùng frame Day 24 `s03f55` với 38 box pre-label. Sau khi rà 10 box đầu, bản mốc còn 35 box và cần thêm 11,2 đơn vị công để khớp v1, giảm từ 12,1 ở pre-label. Sau khi rà hết frame, bản xuất còn 13 box và phần công để khớp v1 còn 4,3. Tổng công từ pre-label đến bản rà hết là 13,6, cao hơn mốc vẽ lại 13 box là 0,6 đơn vị trên frame này. [Báo cáo T1](../../ket-qua/prelabel_report.md)

Nhật ký đã khóa ghi **28/40 lượt mở** và còn 12 lượt theo sổ. Theo thứ tự `lo1` đến `lo6`, số lượt là **3, 3, 6, 8, 8, 0**. Sáu lượt P1 ở `lo1` và `lo2` còn trống mã quan sát, dù đã tính vào ngân sách. Nhóm lấy 60 box QC ở lượt riêng sau khi chốt bản cuối, với seed `04n`. [Kế hoạch](../../ket-qua/audit_plan.md) · [Nhật ký mở box](../../ket-qua/audit_log.csv) · [Mẫu QC](../../ket-qua/qc.csv)

Báo cáo P2 có thêm phép thử T1 dùng cấu hình `best_config.json` với 18 box và ghi 3 lượt T1 thuộc sáu lô. Báo cáo nhóm dùng số liệu T1 đã khóa. Nhật ký có 8 dòng mang mã P2 nhưng thiếu số vòng, nên chưa xác định được 3 lượt T1 này đã nằm trong 28 lượt hay cần tính thêm. [Báo cáo P2](2A202603334_LeHoangDuc.md) · [Nhật ký mở box](../../ket-qua/audit_log.csv)

## Kết quả sáu lô

| Lô | Dấu hiệu ban đầu | Phép sửa giữ lại | Kết quả QC | Quyết định trong bản khóa |
| --- | --- | --- | --- | --- |
| `lo1` | Starter gắn `L-Z`. Cyclist lệch +0,377 m so với mốc cố định và +0,209 m so với nền cục bộ trên 67 box. | Dùng bản gốc. | 10 box, E6 7/10. | **Release**. Nhóm ghi nhận E6 là lỗi model xuất hiện ở nhiều lô. |
| `lo2` | H3 gắn `L-XY`, lệch tâm 0,465 m trên 61 Car. | Dùng bản gốc. | 9 box, E3 2/9 và E4 2/9. | **Release**. Dấu hiệu H3 cũng xuất hiện ở `lo6` dùng chung model. |
| `lo3` | Starter gắn `L-Z` do mốc đáy ở Pedestrian. H1 ở Car đo +0,049 m trên 130 box. | Dùng bản gốc. | 11 box, E6 5/11. | **Release**. E6 chung model. Cần kiểm nền cục bộ của Pedestrian nếu muốn chốt cảnh báo starter. |
| `lo4` | H2 gắn `L-SIZE`. 135/135 Car ngoài Bảng 4.3, trung vị 3,54 × 1,49 × 1,27 m. | Dùng bản gốc. | 11 box, E6 9/11. | **Rework**, nguyên nhân gốc nhóm ghi là `model`. Lỗi kích thước Car riêng lô vẫn còn. |
| `lo5` | Script báo `L-NONE` ở cấp lô. Ba box có cờ E3 được xác định là box ma E6 khi soi. | P4 xóa 3 Pedestrian. Toàn lô giảm 182 xuống 179 box. Hai box khác đạt ở vòng 3. | 9 box, E6 3/9. | **Release** từ bản sửa. Các box ma còn lại cùng kiểu lỗi xuất hiện ở các lô dùng chung model. |
| `lo6` | H1 gắn `L-Z`, đáy Car cao hơn nền trung vị +0,518 m trên 117 box. H3 cũng gắn `L-XY` ở 0,307 m. | Dùng bản gốc. Bản thử dịch Z ở máy local chờ xác minh CVAT. | 10 box, E2 6/10. | **Rework**, nguyên nhân gốc nhóm ghi là `model`. Lỗi độ cao riêng lô vẫn còn. |

Nguồn số liệu nằm ở [ghi chú T3](../../ket-qua/script_note.md), [nhật ký sửa](../../ket-qua/fix_log.csv), [báo cáo sau sửa](../../ket-qua/batch_report_sau_sua.json), [QC](../../ket-qua/qc.csv) và [chẩn đoán đã khóa](../../ket-qua/diagnosis.json). Báo cáo T5 mô tả lỗi theo class, khoảng cách và lô, kèm ba phiếu lỗi. [Báo cáo lỗi model](../../ket-qua/model_defect_report.md) · [Phiếu lỗi](../../ket-qua/tickets/)

## Kết luận chuẩn bị phản biện

Nhóm có căn cứ để giữ các quyết định tại mốc khóa. H2 ở `lo4` cao hơn trung vị các lô đối chiếu 57,4 điểm phần trăm về tỷ lệ Car ngoài Bảng 4.3. H1 ở `lo6` cao hơn trung vị đối chiếu 0,439 m và đi cùng 6/10 box QC có E2. Với `lo5`, số cờ E3 ở Pedestrian giảm từ 3 xuống 0 sau khi xóa ba box E6 và P1 xác nhận hai Car khác đều OK. [Báo cáo T3](../../ket-qua/batch_report.json) · [Nhật ký mở box](../../ket-qua/audit_log.csv) · [Quyết định](../../ket-qua/decision.md)

**Điều nhóm bỏ sót khi đối chiếu nội bộ.** Cờ `L-NONE` ở `lo5` vẫn đi cùng lỗi từng box. Ba box có cờ kích thước E3 cần được đối chiếu với vật thật để xác định đúng lỗi E6. Với cảnh báo độ cao, mốc cố định và mặt đất tại vị trí vật có thể cho kết quả khác nhau, như ở Cyclist `lo1`. Nhóm cần dùng CVAT để kiểm các cờ này trước khi áp dụng phép sửa đồng loạt. [Ghi chú T3](../../ket-qua/script_note.md) · [Nhật ký sửa](../../ket-qua/fix_log.csv)

Phần đối chiếu đáp án Coach ở T7 và kết luận sau phiên phản biện T8 đang chờ biên bản của nhóm. Bộ hồ sơ hiện trình bày phán quyết đã khóa. [Slide chuẩn bị phản biện](../../ket-qua/present.pdf)
