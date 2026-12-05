# Công việc theo yêu cầu bài tập

Bốn phần dưới đây tương ứng bốn mục trình bày phương pháp trong **Mục VI** của notebook đề bài. Đây là cơ sở tổ chức bài làm của nhóm; không nhầm phần 1–4 này với các mục La Mã I–VIII của notebook.

| Phần | Yêu cầu cần trình bày | Trạng thái khi nhập project | Nơi tích hợp |
|---|---|---|---|
| 1. Giả thiết | Dữ kiện đề, tín hiệu, nhiễu, outlier, quan hệ giữa các đỉnh và giới hạn giả thiết | Dương Lễ (2470102) đã thực hiện; chờ nhóm xem xét | [reports/01_assumptions](../reports/01_assumptions/README.md) |
| 2. Hàm mục tiêu | Ký hiệu, biến, công thức loss, ý nghĩa thành phần và lý do lựa chọn | Dương Lễ đã thực hiện và đề xuất M1–M4; chưa chốt mô hình nhóm | [reports/02_models](../reports/02_models/README.md) |
| 3. Phương pháp tối ưu | Thuật toán, chọn tham số, tiêu chí dừng, kiểm tra hội tụ/tính hợp lý | Trần Anh Khoa (2670309) đang thực hiện; có phương án tham khảo từ Dương Lễ | [reports/03_optimization](../reports/03_optimization/README.md) |
| 4. Thực nghiệm | So sánh, trực quan hóa nghiệm, kết quả kiểm tra và giới hạn mô hình | Trần Anh Khoa (2670309) đang thực hiện; có kết quả tham khảo từ Dương Lễ | [reports/04_experiments](../reports/04_experiments/README.md) |

## Đề xuất mô hình hiện có

| Mã | Fidelity | Regularization | Vai trò đề xuất | Cách giải tham khảo |
|---|---|---|---|---|
| M1 | L2 | Laplacian | Baseline toán học | Giải hệ tuyến tính, đối chứng GD |
| M2 | L1 | Laplacian | Đối chứng kháng outlier | ADMM |
| M3 | Huber | Laplacian | Ứng viên ưu tiên thảo luận | Gradient descent |
| M4 | L2 | Graph TV | Đối chứng về biên tín hiệu | ADMM |

Công thức và giới hạn nằm trong [phần 2 của Dương Lễ](../contributions/2470102_duong_le/reports/02_models.md). Đây là phương án do thành viên đề xuất; đề bài không quy định loss hay lambda.

## Các việc tích hợp còn lại

1. Điền đủ MSSV thật và thống nhất một đại diện, giữ MSSV ở dạng chuỗi.
2. Chọn phiên bản đề/loader dùng cho bài cuối; lưu ý khác biệt được ghi trong [INTEGRATION_NOTES.md](INTEGRATION_NOTES.md).
3. Thống nhất objective, quy ước ma trận, tham số, solver và tiêu chí kiểm tra; ghi lại lý do lựa chọn trong phần tương ứng.
4. Đưa mã đã thống nhất vào `src/graph_signal_recovery/`, tích hợp notebook trong `notebooks/` và lưu thực nghiệm mới trong `experiments/`.
5. Hoàn thiện nội dung Mục VI; code Mục VII được khuyến khích nhưng không bắt buộc. Dù có code trong notebook hay không vẫn phải giải thích được cách tạo `x_hat`.
6. Chuẩn bị [bộ bài nộp](../submission/README.md) với notebook bắt buộc, CSV bắt buộc và thuyết minh riêng nếu cần.

`reports/`, `src/`, `notebooks/` và `experiments/` hiện là nơi tiếp nhận phần làm tiếp, không thể hiện rằng nhóm đã có phương án cuối cùng.
