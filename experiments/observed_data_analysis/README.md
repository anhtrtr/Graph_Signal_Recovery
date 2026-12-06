# Phân tích quan sát trên case 20260003

Phân tích quan sát thuộc [đóng góp của Minh Điềm (2670269)](../../contributions/2670269_minh_diem/README.md) cho phần 1–2.

Case này là khóa có sẵn trong [JSON đề gốc](../../assignment/public_cases.json), được chọn vì chính bài tham khảo đã dùng nó. Hai bản JSON có nội dung bằng nhau sau khi đọc, gồm 100 case phiên bản CST-GRAPH-V1. Hai SHA-256 theo byte được lưu trong [kết quả](20260003.json). MSSV 2470102 vắng trong danh sách tra trực tiếp. Gói đóng góp ánh xạ MSSV này sang 20260003. Danh sách nhóm và phiên bản gán đề chính thức còn chờ xác nhận. [Ghi chú về loader](../../docs/INTEGRATION_NOTES.md)

Từ gốc repo, với môi trường theo requirements.txt, chạy:

```powershell
.\.venv\Scripts\python.exe experiments/observed_data_analysis/analyze.py --case 20260003
```

Lệnh yêu cầu khóa case chính xác và ghi lại JSON cùng PNG mang tên case cạnh script. Khi có case được giao, dùng khóa tương ứng và đọc lại kết quả trước khi đưa vào báo cáo nhóm. Các trường nguồn gồm student_id, nodes, positions, edges và y. Với case này, kiểm tra cấu trúc thành công cho chỉ mục 0–31, quan sát hữu hạn, tọa độ hai chiều, đồ thị liên thông và cạnh có trọng số dương, mỗi cạnh vô hướng xuất hiện một lần.

**Cách đọc bảng thống kê.** Mỗi đỉnh góp một quan sát. SD dùng mẫu số n−1, IQR là Q75−Q25, MAD là trung vị độ lệch tuyệt đối khỏi trung vị, chưa nhân hệ số. Với mỗi cặp i<j, lấy khoảng cách Euclid, trị tuyệt đối và bình phương hiệu y. Các trường pairs cho số cặp, cực trị, trung bình và trung vị. Mỗi cạnh có cùng trọng lượng khi tính thống kê mô tả. Bậc đếm số hàng xóm, strength cộng các trọng số tới hàng xóm. Bảng nodes lưu tọa độ, IQR lân cận và độ lệch có dấu của từng quan sát so với trung bình và trung vị các hàng xóm.

Các hệ số rho là tương quan hạng Spearman. Chia cạnh theo thứ tự chiều dài thành ba phần có số cạnh gần bằng nhau. Trong từng phần, thống kê các cặp ngoài cạnh thuộc cùng khoảng chiều dài nhỏ nhất đến lớn nhất. Nhóm trống ghi null. Phép đối chiếu theo dải chỉ giảm một phần khác biệt về khoảng cách. Các cặp có chung đỉnh, vì vậy phân tích dùng thống kê mô tả. Đơn vị vật lý của tọa độ, trọng số và tín hiệu chưa được cung cấp.

![Case 20260003. Trái: mạng cảm biến tô màu theo y, giữa: trọng số theo chiều dài cạnh, phải: chênh lệch tuyệt đối theo khoảng cách cho tất cả các cặp.](20260003.png)

[Mã tái lập](analyze.py) · [Phần 1 và diễn giải kết quả](../../reports/01_assumptions/report.md)
