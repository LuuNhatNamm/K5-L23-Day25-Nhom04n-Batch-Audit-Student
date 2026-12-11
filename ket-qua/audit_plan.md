# Kế hoạch kiểm định · Nhóm 04n

P1 phụ trách tổng hợp. Thông tin đầu vào T2 lấy từ `python check_setup.py --data data --counts`. Các ngưỡng bên dưới dùng để kiểm định trong T3–T4.

| Lô | Frame | Car | Cyclist | Pedestrian | Truck | Bus | Tổng box |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| lo1 | 6 | 142 | 69 | 9 | 0 | 0 | 220 |
| lo2 | 6 | 82 | 34 | 14 | 11 | 4 | 145 |
| lo3 | 6 | 138 | 38 | 7 | 0 | 0 | 183 |
| lo4 | 6 | 135 | 30 | 5 | 0 | 0 | 170 |
| lo5 | 6 | 123 | 49 | 10 | 0 | 0 | 182 |
| lo6 | 6 | 128 | 59 | 5 | 0 | 0 | 192 |

Car và Cyclist có mặt ở cả 6 lô nên dùng cho giả thuyết so sánh liên lô. Truck và Bus chỉ có ở `lo2`, dùng kích thước tham chiếu và bằng chứng tại chỗ khi xem hai class này.

## 1. Giả thuyết

- **H1 · L-Z ở Car.** Một trong `lo1`–`lo6` có đáy box Car dịch cùng chiều so với mặt đường. Với mỗi lô có ít nhất 8 box Car đo được mặt đất, bác bỏ nếu trị tuyệt đối của trung vị sai lệch đáy dưới **0,30 m**, hoặc chênh lệch với trung vị của các lô đối chiếu dưới **0,20 m**. Các lô đối chiếu cũng cần tối thiểu 8 box Car đo được.
- **H2 · L-SIZE ở Car.** Một lô có kích thước Car lệch hệ thống. Với ít nhất 8 box Car mỗi lô, bác bỏ nếu cả ba trung vị dài, rộng, cao nằm trong Bảng 4.3, hoặc tỷ lệ box ngoài bảng dưới **60%**, hoặc tỷ lệ ngoài bảng cao hơn trung vị các lô đối chiếu dưới **25 điểm phần trăm**.
- **H3 · L-XY ở Car.** Một lô có tâm box lệch cùng hướng so với tâm LiDAR. Với ít nhất 8 box Car có từ 5 điểm LiDAR bên trong, bác bỏ nếu độ lớn của vector trung vị lệch tâm XY dưới **0,30 m**, hoặc chênh độ lớn với trung vị các lô đối chiếu dưới **0,15 m**. Kiểm thêm bằng hình chiếu từ trên và góc nhìn bên để phân biệt lệch hộp với cụm điểm dồn về một mặt.
- **H4 · L-YAW ở Cyclist.** Một lô có tỷ lệ Cyclist lệch yaw quá **135°** so với Car gần nhất trong **8 m**. Với ít nhất 6 cặp hợp lệ mỗi lô, bác bỏ nếu tỷ lệ dưới **60%**, hoặc cao hơn trung vị các lô đối chiếu dưới **25 điểm phần trăm**. Xác nhận hướng trên ít nhất 2 lượt xem camera vì hướng Car gần nhất chỉ là dấu hiệu gián tiếp.

Khi thiếu mẫu hoặc không có lô đối chiếu phù hợp, ghi điều kiện chưa kiểm được và cỡ mẫu thực tế. Nếu các lô dùng cùng model đều lệch tương tự, xem lại giả thuyết lỗi riêng của lô và ghi hiện tượng vào báo cáo lỗi model.

## 2. Thống kê sẽ tính

| Chỉ số | Theo class | So với | Ngưỡng cảnh báo dự kiến |
| --- | --- | --- | --- |
| Trung vị `z − h/2` và trung vị `(z − h/2) − ground_z` | Theo class và lô, H1 dùng Car | Mặt đất cục bộ, đáy tham chiếu README và các lô còn lại | H1 yêu cầu đạt cả 0,30 m và 0,20 m |
| Trung vị từng chiều và tỷ lệ có ít nhất một chiều ngoài khoảng | Theo class và lô, H2 dùng Car | Bảng 4.3 và trung vị tỷ lệ của các lô còn lại | H2 yêu cầu trung vị ít nhất một chiều ngoài bảng, tỷ lệ ≥60% và chênh ≥25 điểm phần trăm |
| Trung vị từng thành phần của vector `tâm box − tâm các điểm bên trong box` trên XY, kèm số điểm | Theo class và lô, H3 dùng Car | Tâm LiDAR cục bộ và độ lớn vector trung vị của các lô còn lại | H3 yêu cầu đạt cả 0,30 m và 0,15 m |
| Tỷ lệ cặp Cyclist–Car có lệch yaw >135°, loại dòng không có Car trong 8 m | Cyclist theo lô | Các lô đủ số cặp và camera | H4 yêu cầu tỷ lệ ≥60% và chênh ≥25 điểm phần trăm, sau đó xác nhận bằng camera |
| Tỷ lệ cảnh báo theo mã E, kèm tử số và mẫu số đo được | Theo class và lô | Mốc cờ mỗi box theo guideline và các lô cùng model | Đưa vào danh sách soi theo độ lệch, class, frame và bằng chứng có sẵn |

## 3. Ngân sách 40 lần mở box

| Lô | T1 đã mở | Vòng 2 | Vòng 3 | Dự phòng | Tổng |
| --- | ---: | ---: | ---: | ---: | ---: |
| lo1 | 0 | 4 | 2 | 0 | 6 |
| lo2 | 0 | 4 | 2 | 0 | 6 |
| lo3 | 0 | 4 | 2 | 0 | 6 |
| lo4 | 0 | 4 | 2 | 0 | 6 |
| lo5 | 0 | 4 | 2 | 0 | 6 |
| lo6 | 0 | 4 | 2 | 0 | 6 |
| Dự phòng chung | 0 | 0 | 0 | 4 | 4 |
| **Cộng** | **0** | **24** | **12** | **4** | **40** |

Vòng 1 đọc kết quả script. Vòng 2 ưu tiên 1 box đại diện rồi tối đa 3 box bổ sung để xác nhận một nghi vấn lỗi cả lô, chọn trên các frame khác nhau khi có thể. Với lô không có cờ rõ ràng, chọn 2 box ngẫu nhiên ở các frame khác nhau bằng seed `04n` và ghi frame, box ID. Vòng 3 dành 2 box khác với mẫu dùng để quyết định phép sửa cho mỗi lô đã sửa. Các lượt chưa dùng quay về phần dự phòng theo thống nhất của nhóm.

Mức T1 trong bảng là dự toán bằng 0 vì T1 dùng frame Day 24. Trước khi chốt kế hoạch, đối chiếu nhật ký của cả nhóm. Nếu có lượt T1 thuộc 6 lô Day 25, trừ trước ở dự phòng rồi điều chỉnh phân bổ để tổng vẫn là 40. P3 ghi từng lượt `opened=Y` và mã vai. QC T6 diễn ra sau khi chốt bản sửa và đếm riêng.

## 4. Khi nào dừng, khi nào kết luận

- Giữ nghi vấn khi chỉ số vượt ngưỡng, đủ mẫu, lệch rõ so với các lô khác và quan sát trong CVAT lặp lại cùng kiểu lỗi. Với H4, chỉ kết luận sau khi đối chiếu hướng thực tế trên camera. Kết luận phải có mã lỗi, cỡ mẫu, số đo, phép so sánh và ví dụ frame/box.
- Nếu cảnh báo không lặp trên mẫu hoặc số đo giữa các lô tương tự, kiểm mẫu ngẫu nhiên trong phần lượt đã cấp và ghi bằng chứng còn thiếu. Chọn Hold khi chưa đủ căn cứ cho lô cuối.
- Sau khi sửa, so cùng chỉ số trước/sau và kiểm ít nhất hai box khác. Hoàn tác phép sửa nếu số đo hoặc quan sát cho thấy chất lượng xấu đi. Dừng soi khi hết lượt đã cấp hoặc không còn thay đổi được kết luận bằng lượt soi tiếp theo.

## 5. Thay đổi sau khóa

Ghi giờ, nội dung và lý do cho mỗi thay đổi sau khi đẩy kế hoạch lên fork.
