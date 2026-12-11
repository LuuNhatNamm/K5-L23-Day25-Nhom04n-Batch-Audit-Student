LO4 (P2 -> P3, vòng 1, chỉ từ script)
- Lỗi cấp lô: L-SIZE (H2). Car n=135, 100% ngoài bảng 4.3 (các lô khác 0.426), chênh 0.574.
- Trung vị 3.54/1.49/1.27 m; các lô khác ~4.04/1.73/1.50 m, tức co khoảng 1.14/1.16/1.18 lần.
  base Car -1.70 bình thường (H1 không cờ) -> đáy vẫn đúng chỗ, nếu sửa thì giữ đáy.
- L-Z của luật starter ở lo4 là cảnh báo nhầm (chỉ Cyclist lệch, E2 ở mức nền).
- Đề xuất mở (tối đa 3, đều E3, khác scene): s02f27 p19, s03f52 p13, s04f07 p2 (dự phòng: s05f09 p3)
- Cần xem: box có nhỏ hơn xe thật ở cả 3 chiều không, đáy có chạm đất không.
- Ý tưởng sửa nếu đủ bằng chứng: nhân l,w,h của mọi Car với ~1.16, giữ x,y và đáy.
  Kiểm bằng cách chạy lại script, ty_le_ngoai_bang của H2 phải giảm về ~0.4.

LO3 (P2 -> P3, vòng 1, chỉ từ script)
- Không có lỗi cấp lô: H1–H4 đều không cờ. L-Z của luật starter là cảnh báo nhầm.
- E2 ở mức nền (Car 22%, Cyclist 39%), dồn vào s01f33, s03f45, s05f24 -> mặt đất khó đo ở các frame dày.
- Pedestrian n=7 base -1.73 (ref -1.46), mẫu quá nhỏ để kết luận.
- Không cần sửa. Nếu cần bằng chứng "nhầm" cho slide 3, mở tối đa 1–2 box: Ped s03f45 p23, Car s01f33 p4.
