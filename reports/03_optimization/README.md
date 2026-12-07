# Phần 3 — Phương pháp tối ưu

**Trạng thái:** đã có đóng góp báo cáo cho M1 (giải hệ tuyến tính và đối chứng Gradient Descent trên $L_W$, $L_0$) từ [Trung Anh (2670252)](../../contributions/2670252_trung_anh/reports/03_m1_optimization.md); các phần còn lại chờ nhóm hoàn thiện và tích hợp vào `report.md`. Có [phương án tham khảo của Dương Lễ](../../contributions/2470102_duong_le/reports/03_04_reference.md) và [solver tham khảo](../../contributions/2470102_duong_le/src/solver_reference.py).

Phần cần bàn giao vào `report.md`: thuật toán cho objective đã chọn, đạo hàm hoặc dưới đạo hàm, cập nhật, cách chọn tham số/bước học, khởi tạo, tiêu chí dừng, giới hạn vòng lặp, kiểm tra điều kiện tối ưu và chi phí tính toán. Mã thống nhất đặt ở `src/graph_signal_recovery/`. Chạy hết vòng lặp không tự chứng minh hội tụ.

Theo [phần 2](../02_models/report.md), solver M1 hiện có dùng $L_W$. Khi chạy đối chứng M1 đồng đều, truyền riêng $L_0$ và ghi tên biến thể cạnh kết quả.
