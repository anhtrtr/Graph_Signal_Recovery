# Mã dùng chung của nhóm

Chưa có mã được nhóm chốt trong thư mục này. Loader và solver đang có nằm trong [đóng góp của Dương Lễ](../../contributions/2470102_duong_le/src/).

Khi tích hợp, có thể chia thành `data.py` (đọc dữ liệu/ánh xạ được thống nhất), `graph.py` (ma trận đồ thị), `models.py` (objective), `solvers.py` (thuật toán và diagnostics) và `submission.py` (kiểm tra/xuất CSV). Chỉ tạo module khi có phần triển khai thực tế; không cần sao chép nguyên các solver ứng viên vào đây trước khi chọn.

Thống nhất giao diện nhận `G`, `y`, mô hình và tham số; trả về `x_hat` theo thứ tự đỉnh và thông tin kiểm tra hội tụ. Không thay đổi dữ liệu đề trong quá trình chạy.
