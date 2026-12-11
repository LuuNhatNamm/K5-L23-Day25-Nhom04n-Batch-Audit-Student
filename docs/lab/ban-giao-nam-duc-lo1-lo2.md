# T4 vòng 1 · Nam bàn giao Đức · lo1 và lo2

Nguồn là [báo cáo T3](../../ket-qua/batch_report.json) và [cờ từng box](../../ket-qua/flags.csv) tại commit bb23800. Phạm vi tính là bán kính ngang 50 m. Các số liệu giúp chọn box để soi ở vòng 2. Vòng đọc chưa mở box trong CVAT.

## Cảnh báo từ script và đối chiếu kế hoạch T2

| Lô | Cảnh báo cả lô của script | Cờ từng box | Kết luận để bàn giao |
| --- | --- | --- | --- |
| `lo1` | `L-Z` do Cyclist và Pedestrian vượt ngưỡng 0,25 m so với đáy tham chiếu. Cyclist −1,183 m so với −1,560 m, chênh **+0,377 m** (`n=69`). Pedestrian −1,140 m so với −1,460 m, chênh **+0,320 m** (`n=9`). Car −1,627 m so với −1,740 m, chênh +0,113 m (`n=141`). | **100/219 box** có cờ. Tổng 110 cờ gồm E2 = 90, E3 = 2, E6 = 18. | Xem mặt đường cục bộ trong Side. Trung vị đáy trừ mặt đất cục bộ là **+0,209 m** ở Cyclist (`n=67`) và **+0,125 m** ở Pedestrian (`n=9`). Cyclist ở `lo4` cũng có trung vị tương tự (+0,213 m). Giữ `L-Z` ở mức nghi vấn. |
| `lo2` | `L-XY` ở Car theo H3. Cả 5 lô còn lại đủ mẫu để đối chiếu. | **21/114 box** có cờ. Tổng 26 cờ gồm E2 = 15, E3 = 10, E6 = 1. | Ưu tiên kiểm **nghi `L-XY` ở Car**. Trung vị vector `tâm box − tâm điểm LiDAR bên trong` là **(+0,461; +0,060) m**. Độ lớn **0,465 m** (`n=61`) so với trung vị 5 lô đối chiếu **0,103 m**, chênh **0,362 m**. Cả hai vượt ngưỡng H3 của kế hoạch là 0,30 m và 0,15 m. |

Quy tắc đang chạy `batch_rule_base` chỉ so đáy box với tham chiếu theo class, dùng ngưỡng 0,25 m và mẫu tối thiểu 5. H1 của kế hoạch T2 dùng mặt đất cục bộ và đối chiếu liên lô. Trung vị Car so với mặt đất cục bộ là 0,068 m ở `lo1` (`n=131`) và 0,079 m ở `lo2` (`n=55`), đều dưới 0,30 m. Xem toàn bộ ngưỡng và kết quả trong [ghi chú T3](../../ket-qua/script_note.md).

Các chỉ số bổ sung được đo bằng `ground_z`, `points_in` và `neighbors` trong cùng script. Tỷ lệ Car ngoài Bảng 4.3 là 60/141 (**42,6%**) ở `lo1` và 30/61 (**49,2%**) ở `lo2`, đều dưới ngưỡng H2 là 60%. Cyclist lệch hướng trên 135° so với Car gần nhất trong 8 m có 9/35 cặp (**25,7%**) ở `lo1`. `lo2` chỉ có 3 cặp hợp lệ, dưới mức 6 của H4.

## Box ưu tiên nếu soi ở vòng 2

| Lô | Frame | `box_id` | `pp_id` trong CVAT | Class | Dấu hiệu |
| --- | --- | --- | --- | --- | --- |
| `lo2` | `s02f22` | `p19` | `p19` | Car | Lệch tâm (+0,702; +0,159) m, 265 điểm trong box |
| `lo2` | `s01f44` | `p7` | `p7` | Car | Lệch tâm (+0,857; +0,531) m, 94 điểm trong box |
| `lo2` | `s04f12` | `p19` | `p19` | Car | Lệch tâm (+0,675; +0,736) m, 1.810 điểm trong box |
| `lo1` | `s01f29` | `p19` | `147` | Cyclist | Đáy cao hơn mặt đất ước lượng +0,209 m, gần trung vị class |
| `lo1` | `s05f39` | `p24` | `658` | Cyclist | Đáy cao hơn mặt đất ước lượng +0,416 m, 211 điểm trong box |
| `lo1` | `s01f59` | `p17` | `430` | Pedestrian | Đáy cao hơn mặt đất ước lượng +0,414 m, 55 điểm trong box |

Ưu tiên `lo2` trước. Dùng Top và Side để kiểm tâm hộp so với hình dạng vật thật, vì điểm LiDAR có thể dồn về phía nhìn thấy của xe. Với `lo1`, soi một Cyclist gần trung vị rồi đối chiếu các ví dụ E2 đã liệt kê ở frame khác. Tra đúng cặp `frame` và `pp_id` vì ID `p19` của `lo2` xuất hiện ở nhiều frame. Ghi `opened=Y` vào nhật ký khi mở box ở vòng 2.
