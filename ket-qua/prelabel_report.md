# Pre-label có tiết kiệm công không · Nhóm 04n

P1 chọn `s03f55`, một frame thuộc phần L1 của Day 24. Pre-label được chạy lại bằng PointPillars Day 14 với cấu hình mặc định nhóm từng dùng ở L1. CSV tham chiếu là `r2_L1_K2.csv` trong bản v1 khóa ở `904ce4ef20a9475888c197c60e99d17ce901a345`. Trên CVAT máy Nam, task `D25-04N-T1-s03f55` là task 75, job 78.

## Đo công sửa

| So sánh | Giữ nguyên | Sửa | Xóa | Thêm | Công sửa |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Pre-label → bản CVAT sau rà | Chờ rà CVAT | | | | |
| Pre-label → Day 24 v1 | 7 | 4 | 27 | 2 | 12,1 |
| Bản CVAT sau rà → Day 24 v1 | Chờ rà CVAT | | | | |

Lệnh đo `python scripts/prelabel.py cost local/t1_pre.csv local/day24_v1.csv --frame s03f55`. Trong bán kính 50 m, pre-label có **38** box và v1 có **13**. So với công vẽ lại 13 box là **13**, công sửa để khớp v1 thấp hơn **0,9 đơn vị**, tương đương **6,9%**. Đây là số đo với v1 làm mốc đối chiếu.

## Kiểm bằng `checks.py` của Day 24

Script tạo **20 cờ trên 17/38 box**, gồm 14 cờ E2 và 6 cờ E6. Box `p14` được gắn E6 và không có box ghép ở v1 theo ngưỡng IoU BEV 0,5. Cần soi LiDAR để xác nhận. Box `p12` không có cờ dù yaw lệch **179,3°** so với box `789` của v1, trong khi tâm và kích thước trùng nhau. Đây là một ca cần đối chiếu đầu xe bằng camera.

## 3 box có căn cứ tạm giữ từ đối chiếu v1

| Frame | Box ID | Class | `pp_score` | Lý do |
| --- | --- | --- | ---: | --- |
| `s03f55` | `p1` | Car | 0,954 | Tâm, kích thước và yaw trùng box `782` của v1, ở 14,9 m |
| `s03f55` | `p2` | Car | 0,930 | Tâm, kích thước và yaw trùng box `783` của v1, ở 37,0 m |
| `s03f55` | `p3` | Car | 0,926 | Tâm, kích thước và yaw trùng box `784` của v1, ở 9,4 m |

## 3 box cần nghi ngờ khi soi trong CVAT

| Frame | Box ID | Class | `pp_score` | Lý do |
| --- | --- | --- | ---: | --- |
| `s03f55` | `p5` | Car | 0,781 | Yaw lệch 178,5° so với box `786` của v1 |
| `s03f55` | `p6` | Car | 0,760 | Yaw lệch 179,5° so với box `787` của v1 |
| `s03f55` | `p10` | Cyclist | 0,589 | Không tìm được cặp đạt IoU BEV 0,5 trong v1 và script chưa gắn cờ |

## Rà 10 box đầu theo `pp_id`

| `pp_id` | Box trong CSV | Đề xuất để kiểm lại trong CVAT |
| --- | --- | --- |
| 0, 1, 2, 3, 8 | `p1`, `p2`, `p3`, `p4`, `p9` | Kiểm nhanh và cân nhắc giữ, cả 5 ghép với v1 dưới ngưỡng phải sửa |
| 4, 5 | `p5`, `p6` | Kiểm đầu xe qua camera, cân nhắc sửa yaw nếu hình ảnh xác nhận |
| 6, 7, 9 | `p7`, `p8`, `p10` | Kiểm cụm LiDAR và camera, mỗi box hiện thiếu cặp ghép với v1 |

Ba Car có điểm trên 0,92 trong mẫu minh họa giữ được hình học của v1 ở khoảng 9,4–37,0 m. Hai Car trên 0,75 vẫn có chênh yaw gần 180°. Cần hoàn tất lượt rà 10 box và ghi vật thật bị bỏ sót trước khi xuất `local/t1_final.csv` và tính hai hàng còn lại.
