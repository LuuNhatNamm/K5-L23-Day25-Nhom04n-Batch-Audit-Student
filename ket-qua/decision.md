# Quyết định cho 6 lô · Nhóm 04n

Seed QC: `random.seed("04n")` · lệnh: `python scripts/qc_sample.py draw data --group 04n --fixed ket-qua --out ket-qua/qc.csv` · số box: **60**

| Batch | Quyết định | Lỗi hàng loạt | Số lỗi `chinh` trong mẫu | Số lỗi `nang` | Nguyên nhân gốc | Số liệu |
|---|---|---|---:|---:|---|---|
| lo1 | Release | L-OTHER · E6 | 1 | 7 | model | E6 7/10; cùng lỗi box ma xuất hiện ở nhiều lô dùng chung model, H1 Car không cho thấy lệch đáy cấp lô. Xem [diagnosis.json](diagnosis.json). |
| lo2 | Release | L-XY | 4 | 0 | model | H3 0,465 m (n=61); cùng L-XY ở lo6 dùng chung model. QC E3 2/9, E4 2/9, lỗi box rải rác. |
| lo3 | Release | L-OTHER · E6 | 1 | 5 | model | E6 5/11; cùng lỗi box ma xuất hiện ở nhiều lô dùng chung model. H1 Car base-ground +0,049 m (n=130), dưới 0,30 m. |
| lo4 | Rework | L-SIZE | 1 | 9 | model | 135/135 Car gốc ngoài Bảng 4.3, median 3,54×1,49×1,27 m; QC E6 9/11 và không có bản sửa sau vòng 2. |
| lo5 | Release | L-OTHER · E6 | 0 | 3 | model | Đã xóa 3 Pedestrian không có người. Hai box xác minh vòng 3 đều OK. QC sau sửa E6 3/9, cùng hiện tượng xuất hiện ở các lô khác dùng chung model. |
| lo6 | Rework | L-Z | 6 | 4 | model | H1 Car base-ground +0,518 m (n=117); QC E2 6/10, chưa có bản sửa. |

Dùng luật quyết định trong README. QC gợi ý Rework cho `lo1`, `lo3`, `lo5` vì E6 lặp trên 30% mẫu; nhóm ghi nhận đây là cùng lỗi box ma của model ở nhiều lô và Release các lô đó theo quy tắc lỗi chung của model. Giữ Rework cho `lo4` (L-SIZE riêng lô) và `lo6` (L-Z riêng lô), vì các sai lệch cấp lô còn tồn tại sau vòng sửa; chưa có bản sửa cho hai lô này. `lo2` Release vì L-XY cũng xuất hiện ở `lo6` dùng cùng model; QC chỉ thấy E3/E4 rải rác.

Nhật ký T4 ghi 28 lượt `opened=Y`. Các số lượt theo lô trong `diagnosis.json` lấy từ `audit_log.csv`. Mẫu QC gồm 60 box và được đếm riêng.

P1 xác nhận giữ quyết định **Rework** của P4 cho `lo6`. Bộ kết quả dùng pre-label gốc của lô này.
