# Minh Điềm · Biến thể M1 để kiểm tra vai trò trọng số

Giữ M1 có trọng số của Dương Lễ làm mốc. M1 cộng hai loại chi phí: sửa một số đo và để hai cảm biến kề nhau có giá trị khác nhau. Bổ sung một đối chứng chỉ thay hệ số ở loại chi phí thứ hai.

| Phương án | Phạt ở mỗi đỉnh | Phạt ở mỗi cạnh trước hệ số chung $\lambda/2$ |
|---|---|---|
| M1 gốc | $(x_i-y_i)^2/2$ | $w_{ij}(x_i-x_j)^2$ |
| M1 đồng đều | $(x_i-y_i)^2/2$ | $(x_i-x_j)^2$ |

Ví dụ hai giá trị đề xuất chênh 2 trên một cạnh có trọng số 0,7. Cạnh đó góp 2,8 trong tổng của M1 gốc và 4 trong tổng của biến thể. Giữ cùng tập cạnh, số đo và $\lambda$ cho phép thấy tác động tổng hợp của việc đổi hệ số. Trọng số trung bình trên case này khoảng 0,833. Khi diễn giải chênh lệch giữa hai nghiệm, cần tính đến cả việc tổng mức phạt thay đổi.

Hai chiều so sánh trả lời hai câu hỏi riêng. M1 so với M1 đồng đều kiểm tra cách xử lý **cạnh**. M1 so với M2 hoặc M3 kiểm tra cách tin **số đo ở đỉnh** khi nó khác xa hàng xóm. Chênh lệch quan sát chưa đủ để ưu tiên Huber hoặc kết luận bỏ trọng số sẽ cải thiện sai số so với tín hiệu thật.

[Định nghĩa ma trận, điều kiện tối ưu và bàn giao](../../../reports/02_models/report.md) · [M1–M4 của Dương Lễ](../../2470102_duong_le/reports/02_models.md)
