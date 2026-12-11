# Ghi chú script T3 · Nhóm 04n

Chạy `python src/batch_checks.py data --out ket-qua/batch_report.json --flags ket-qua/flags.csv` trên đủ 6 lô gốc. Script xét box trong bán kính ngang 50 m. Mỗi lô dùng năm lô còn lại làm tập đối chiếu, chỉ lấy những lô đủ mẫu cho từng quy tắc. Khi chạy với `--fixed`, số đo của mỗi lô lấy từ bản đã sửa nếu có.

## Quy tắc, ngưỡng và kết quả

| Quy tắc | Ngưỡng theo kế hoạch T2 | Cảnh báo trong lần chạy |
| --- | --- | --- |
| H1 · `L-Z` ở Car | Ít nhất 8 box đo được mặt đất. Trị tuyệt đối trung vị đáy trừ mặt đất ≥ 0,30 m, chênh với trung vị các lô đối chiếu ≥ 0,20 m. | `lo6` · **+0,518 m** trên 117 Car, cao hơn trung vị đối chiếu **+0,439 m**. |
| H2 · `L-SIZE` ở Car | Ít nhất 8 box. Trung vị ít nhất một chiều nằm ngoài Bảng 4.3, tỷ lệ ngoài bảng ≥ 60% và cao hơn đối chiếu ≥ 25 điểm phần trăm. | `lo4` · **135/135 Car** ngoài bảng, cao hơn trung vị đối chiếu **57,4 điểm phần trăm**. Trung vị dài × rộng × cao là **3,54 × 1,49 × 1,27 m**. |
| H3 · `L-XY` ở Car | Ít nhất 8 box có từ 5 điểm LiDAR bên trong. Độ lớn vector trung vị `tâm box − tâm điểm` ≥ 0,30 m, cao hơn đối chiếu ≥ 0,15 m. | `lo2` · **0,465 m** trên 61 Car, chênh **0,362 m**. `lo6` · **0,307 m** trên 120 Car, chênh **0,204 m**. |
| H4 · `L-YAW` ở Cyclist | Ít nhất 6 cặp Cyclist–Car gần nhất trong 8 m. Tỷ lệ lệch hơn 135° ≥ 60%, cao hơn đối chiếu ≥ 25 điểm phần trăm. | Không có lô vượt cả hai ngưỡng. `lo2` chỉ có **3 cặp**, nên H4 chưa đủ mẫu. |

Quy tắc `batch_rule_base` từ starter vẫn trả cờ `L-Z` cho `lo1`, `lo3`, `lo4` và `lo6` khi độ lệch đáy so với mốc cố định theo class vượt 0,25 m, với tối thiểu 5 box. `lo5` có `L-NONE` trong lần chạy này. `lo6` có hai dòng `L-Z` vì starter và H1 cung cấp hai nguồn bằng chứng cho cùng một mã lỗi.

## Cờ từng box

Có **516 cờ** trong `flags.csv`. Tỷ lệ dưới đây tính trên tổng số box trong từng lô sau khi lọc 50 m. Một box có thể nhận nhiều cờ.

| Lô | Số box xét | Box có cờ | E2 | E3 | E6 |
| --- | ---: | ---: | ---: | ---: | ---: |
| `lo1` | 219 | 100 | 90 (41,1%) | 2 (0,9%) | 18 (8,2%) |
| `lo2` | 114 | 21 | 15 (13,2%) | 10 (8,8%) | 1 (0,9%) |
| `lo3` | 183 | 51 | 47 (25,7%) | 2 (1,1%) | 4 (2,2%) |
| `lo4` | 170 | 81 | 52 (30,6%) | 49 (28,8%) | 9 (5,3%) |
| `lo5` | 182 | 66 | 61 (33,5%) | 3 (1,6%) | 10 (5,5%) |
| `lo6` | 192 | 137 | 135 (70,3%) | 0 (0,0%) | 8 (4,2%) |

## Cảnh báo dễ nhầm và điểm cần soi ở T4

- **`lo1`, `lo3`, `lo4` · Cờ `L-Z` của starter.** Quy tắc dùng một mốc đáy cố định, nên cao độ địa hình và nhóm đối tượng có thể làm cờ lệch. Ví dụ, Cyclist `lo1` cao hơn mốc cố định **0,377 m**, còn độ lệch trung vị so với mặt đất cục bộ là **+0,209 m** trên 67 box. Cần xác minh ở góc Side trước khi chốt lỗi cả lô.
- **`lo2` và `lo6` · Cờ `L-XY`.** Tâm các điểm LiDAR bên trong box có thể lệch về phía đang quan sát. Soi góc Top trên nhiều frame để đối chiếu với hình dạng vật. Ở `lo6`, độ lệch XY sát ngưỡng và cùng xuất hiện cờ độ cao. Nếu xác nhận và sửa độ cao, chạy lại H3 trên bản đã sửa rồi mới quyết định có dịch ngang hay không.
- **Yaw và lỗi ngoài phạm vi script.** Car gần nhất chỉ là dấu hiệu về hướng Cyclist. Khi nghi lỗi yaw, xem camera ít nhất 2 lượt để xác nhận. Lỗi sai class, vật bị bỏ sót và occluded sai cần đối chiếu trực quan. Cờ E6 do ít điểm LiDAR có thể gồm vật thật ở xa hoặc bị che.

Các cờ trên được đo trước lượt soi T4. Bản ghi này chưa có xác nhận trực quan về đúng hoặc sai của từng cảnh báo.
