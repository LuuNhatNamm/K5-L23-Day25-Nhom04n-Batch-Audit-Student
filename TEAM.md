# TEAM · Day 25

- Mã nhóm: 04n
- Lớp: K5-L23

Nhóm 04n có 4 người, dùng mã `P1`–`P4` trong nhật ký. Cả nhóm theo một [luồng công việc từ T1 đến nộp bài](docs/lab/huong-dan-nhom-04n.html#quy-trinh). Hồ sơ trước khi khóa đã gom đến T6, gồm báo cáo T3, nhật ký T4, báo cáo lỗi model và kết quả QC. Quyết định cho từng lô nằm trong [bảng quyết định](ket-qua/decision.md).

## Thành viên

Mỗi người một dòng. Giữ nguyên cột MSSV vì `labkit` đối chiếu cột này với tên tệp báo cáo cá nhân.

| MSSV | Họ và tên | Mã vai | Phần việc |
| --- | --- | --- | --- |
| 2A202603243 | Lưu Nhật Nam | P1 | Đã hoàn thành T1 và T2. Điều phối bàn giao T4, soát kết luận và phụ trách hồ sơ Git. |
| 2A202603334 | Lê Hoàng Đức | P2 | Hoàn thiện T3, bàn giao báo cáo 6 lô, gom các bản sửa đã xác minh và chạy lại script. |
| 2A202604042 | Trần Hữu Thủy | P3 | Gộp nhật ký và theo dõi ngân sách T4. Dùng bằng chứng T1 và T4 để viết báo cáo lỗi model và phiếu lỗi T5. |
| 2A202603241 | Nguyễn Mạnh Quang | P4 | Rút mẫu QC từ bản cuối, gộp kết quả và soạn quyết định 6 lô ở T6. |

## Bàn giao T4

| Lô | Máy giữ task | Vòng 1 đọc cảnh báo | Vòng 2 soi và sửa | Vòng 3 xác minh |
| --- | --- | --- | --- | --- |
| `lo1`, `lo2` | Nam | P1 · Nam | P2 · Đức | P3 · Thủy |
| `lo3`, `lo4` | Đức | P2 · Đức | P3 · Thủy | P4 · Quang |
| `lo5` | Thủy | P3 · Thủy | P4 · Quang | P1 · Nam |
| `lo6` | Quang | P4 · Quang | P1 · Nam | P2 · Đức |

Mỗi lô đi qua ba người theo đúng bảng. Làm lô nào thì dùng máy giữ task của lô đó. Máy Đức giữ đủ dữ liệu 6 lô để chạy script và gom bản cuối cho Quang rút mẫu. Khi đến T6, người giữ máy QC các lô trên máy mình theo danh sách Quang chia. [Quy định lab](RULES.md)
