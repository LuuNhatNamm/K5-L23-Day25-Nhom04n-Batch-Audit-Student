# Pre-label có tiết kiệm công không · Nhóm 04n

P1 chọn `s03f55`, một frame thuộc phần L1 của Day 24. Pre-label được chạy lại bằng PointPillars Day 14 với cấu hình mặc định nhóm từng dùng ở L1. CSV tham chiếu là `r2_L1_K2.csv` trong bản v1 khóa ở `904ce4ef20a9475888c197c60e99d17ce901a345`. Bản mốc đã xuất từ job 78 sau khi Nam rà `pp_id` 0–9 và bấm Save. CSV đo là `local/t1_final.csv`.

## Đo công sửa

| So sánh | Giữ nguyên | Sửa | Xóa | Thêm | Công sửa |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Pre-label → bản CVAT sau rà 10 box | 32 | 3 | 3 | 0 | 2,4 |
| Pre-label → Day 24 v1 | 7 | 4 | 27 | 2 | 12,1 |
| Bản CVAT sau rà 10 box → Day 24 v1 | 7 | 4 | 24 | 2 | 11,2 |

Chạy `python scripts/prelabel.py cost` cho ba cặp tệp trên với `--frame s03f55`. Trong bán kính 50 m, pre-label có **38 box**, bản mốc 10 box có **35 box** và v1 có **13 box**. Mức **32 giữ** ở hàng đầu gồm 4 box giữ trong lượt rà và 28 box ngoài lượt rà. So với công vẽ lại 35 box trong bản mốc, lượt sửa tốn **2,4 thay vì 35 đơn vị**. Tại thời điểm chốt bản mốc, 28 box còn lại chưa được rà.

Nếu lấy 13 box v1 làm đích, vẽ lại tốn **13 đơn vị**. Sửa từ pre-label tốn **12,1** (tiết kiệm **6,9%**) và phần công còn lại sau lượt rà là **11,2** (thấp hơn công vẽ lại **13,8%**). Lượt rà làm công còn lại giảm **0,9 đơn vị**, tương đương **7,4%** so với 12,1 ban đầu.

## Kiểm bằng `checks.py` của Day 24

Script tạo **20 cờ trên 17/38 box**, gồm 14 cờ E2 và 6 cờ E6. Box `p14` được gắn E6 và thiếu cặp ghép ở v1 theo ngưỡng IoU BEV 0,5. Box này nằm ngoài lượt rà 10 box và còn chờ xác minh. Trong lượt rà, `p10` bị xóa dù script không gắn cờ. Script cũng bỏ sót chênh yaw **179,3°** giữa `p12` và box `789` của v1.

## 3 box đã giữ sau khi rà

| Frame | Box ID | Class | `pp_score` | Lý do |
| --- | --- | --- | ---: | --- |
| `s03f55` | `p1` | Car | 0,954 | Tâm, kích thước và yaw trùng box `782` của v1, ở 14,9 m |
| `s03f55` | `p2` | Car | 0,930 | Tâm, kích thước và yaw trùng box `783` của v1, ở 37,0 m |
| `s03f55` | `p3` | Car | 0,926 | Tâm, kích thước và yaw trùng box `784` của v1, ở 9,4 m |

## 3 box cho thấy điểm tin cậy cần được kiểm lại

| Frame | Box ID | Class | `pp_score` | Lý do |
| --- | --- | --- | ---: | --- |
| `s03f55` | `p5` | Car | 0,781 | Đã chỉnh tâm ngang và chiều dài. Yaw của bản mốc còn lệch 178,5° so với box `786` của v1. |
| `s03f55` | `p6` | Car | 0,760 | Sau khi sửa, chênh yaw so với box `787` của v1 giảm từ 179,5° xuống 0,8°. |
| `s03f55` | `p10` | Cyclist | 0,589 | Đã xóa khi rà. Hộp gốc thiếu cặp đạt IoU BEV 0,5 trong v1. |

## Rà 10 box đầu theo `pp_id`

| `pp_id` | Box trong CSV gốc | Kết quả theo bản đã Save |
| --- | --- | --- |
| 0, 1, 2, 3 | `p1`, `p2`, `p3`, `p4` | Giữ 4 Car. |
| 4 | `p5` | Sửa vị trí ngang và chiều dài. Chiều dài từ 3,88 m xuống 3,59 m. |
| 5 | `p6` | Sửa vị trí, kích thước và xoay khoảng 179,7°. |
| 8 | `p9` | Chỉnh tâm và kích thước Cyclist. Chiều dài từ 2,06 m xuống 1,55 m. |
| 6, 7, 9 | `p7`, `p8`, `p10` | Xóa 3 Cyclist. |

Ba Car có điểm trên 0,92 trong mẫu minh họa giữ được hình học của v1 ở khoảng 9,4–37,0 m. Hai Car có điểm trên 0,75 vẫn cần đối chiếu hướng. Hai Bus của v1 ở khoảng **21,6 m** và **32,5 m** còn thiếu cặp ghép với bản mốc 10 box theo IoU BEV 0,5.

## Kết quả bổ sung sau khi rà toàn frame

Nam rà tiếp 28 box còn lại và lưu job 78. Bản rà toàn frame xuất vào `local/t1_full_frame.csv` và `local/t1_full_frame.json`. Bản mốc 10 box lưu riêng tại `local/t1_final.csv` và `local/t1_final.json`. SHA-256 của các tệp bản mốc khớp trước và sau lần xuất này.

Theo `pp_id`, lượt rà 28 box **sửa 6 và xóa 22**, trong đó `pp_id` 27 và 28 được đổi từ Car sang Bus và chỉnh hình học. Bảy box còn lại từ lượt rà đầu giữ nguyên giữa hai bản xuất. Bản toàn frame có **13 cuboid**, gồm 10 Car, 1 Cyclist và 2 Bus.

| So sánh bổ sung với `cost --frame s03f55` | Giữ nguyên | Sửa | Xóa | Thêm | Công sửa |
| --- | ---: | ---: | ---: | ---: | ---: |
| Pre-label → bản rà toàn frame | 4 | 7 | 27 | 2 | 13,6 |
| Bản mốc 10 box → bản rà toàn frame | 7 | 4 | 24 | 2 | 11,2 |
| Bản rà toàn frame → Day 24 v1 | 6 | 6 | 1 | 1 | 4,3 |

Số thao tác trong bảng dựa trên ghép hình học IoU BEV ≥ 0,5. Hai box được đổi sang Bus giữ `pp_id` cũ, nhưng phép ghép ghi chúng thành xóa box gốc và thêm box mới vì hình học đã thay đổi. Công ước tính để đi từ pre-label đến bản rà toàn frame là **13,6**, cao hơn mốc vẽ lại 13 box là **0,6 đơn vị** (4,6%). Phần công còn lại để khớp v1 giảm từ **11,2** ở bản mốc 10 box xuống **4,3** sau rà toàn frame.

Bus `pp_id` 28 ghép với Bus `794` của v1 ở khoảng 32,5 m, IoU BEV **0,756**. Bus `793` của v1 ở khoảng **21,6 m** vẫn thiếu cặp đạt ngưỡng. Bus `pp_id` 27 trong bản toàn frame ở khoảng **40,8 m** cũng chưa có cặp trong v1. Hai điểm này được giữ làm chênh lệch đối chiếu giữa hai bản.
