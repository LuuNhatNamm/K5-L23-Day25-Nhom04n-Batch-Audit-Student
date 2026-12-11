# T4 vòng 1 · Thủy bàn giao Quang · lo5

CVAT trên máy Thủy · `D25-NHOM4N-lo5` · Task **53** · Job **57** · 6 frame.

Nguồn số liệu là `ket-qua/batch_report.json`, `ket-qua/flags.csv` và `ket-qua/script_note.md` trên nhánh `LuuNam` tại commit `bb23800`. Phạm vi tính là bán kính ngang 50 m. Các mẫu bên dưới được chọn từ kết quả script cho vòng 2.

## Cảnh báo từ script

| Lô | Cảnh báo cấp lô | Cờ từng box | Kết luận để bàn giao |
| --- | --- | --- | --- |
| `lo5` | `L-NONE` | **66/182 box** có ít nhất một cờ. Có 61 cờ E2, 3 cờ E3 và 10 cờ E6. Một box có thể có nhiều cờ. | Chưa có cảnh báo lỗi cả lô theo script. Ưu tiên kiểm E2 nếu cần soi và đối chiếu đáy box với mặt đường tại vị trí xe. |

## Box ưu tiên nếu soi ở vòng 2

| Frame | `box_id` | `pp_id` trong CVAT | Class | Dấu hiệu từ script |
| --- | --- | --- | --- | --- |
| `s01f18` | `p1` | `316` | Car | E2. Đáy box ở −2,171 m. |
| `s02f33` | `p2` | `166` | Car | E2. Đáy box ở −1,411 m. |
| `s04f13` | `p5` | `11` | Car | E2. Đáy box ở −0,718 m. |

Các độ cao trong bảng là tọa độ đáy box, tính bằng `z − h/2`. Nếu Quang mở mẫu, dùng góc Side để so với mặt đất cục bộ và ghi `opened=Y` cùng nhận xét thực tế vào `audit_log.csv`. Chưa đề xuất sửa hàng loạt ở vòng đọc.
