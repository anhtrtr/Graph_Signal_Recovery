> Dương Lễ · MSSV 2470102. Trích nguyên nội dung từ Mục VI của [notebook tham khảo](../notebooks/REFERENCE_RUN_2470102_DO_NOT_SUBMIT.ipynb); chỉ điều chỉnh cấp tiêu đề và đường dẫn hình để đọc trên GitHub. Chưa phải quyết định cuối cùng của nhóm.

# 1. Giả thiết về tín hiệu, nhiễu và các đỉnh gần nhau

**Dữ kiện đề.** Mạng cảm biến là đồ thị vô hướng, liên thông, có trọng số $G=(V,E,W)$; biết $y$, tọa độ 2D và cạnh/trọng số. Có nhiễu đo và có thể có outlier. Tín hiệu thật $x^\star$ bị ẩn; $x$ là biến tối ưu, $\hat x$ là nghiệm. Mục tiêu là ước lượng đủ $n$ giá trị, đúng thứ tự đỉnh $0,\ldots,n-1$. Không tự suy ra cơ chế sinh nhiễu hay ý nghĩa vật lý của trọng số.

| Giả thiết do nhóm đề xuất | Hệ quả đối với mô hình |
|---|---|
| H1. $y_i=x_i^\star+\varepsilon_i$; nhiễu thường có tâm gần 0, phương sai hữu hạn. | Fidelity phạt độ lệch khỏi $y$. Gaussian iid cùng phương sai là trường hợp lý tưởng, không phải dữ kiện đề. |
| H2. Tín hiệu thật có xu hướng trơn cục bộ trên cạnh. | Regularization phạt chênh lệch giữa hai đầu cạnh. |
| H3. Trọng số dương lớn thể hiện ràng buộc trơn mạnh hơn (giả thiết mô hình). | Dùng đúng $w_{ij}$ nguồn, không tự đổi cạnh hoặc suy ra xác suất lỗi. |
| H4. Có thể có sai lệch lớn tại ít đỉnh, nhưng biên thật cũng có thể tồn tại. | So sánh loss kháng nhiễu; không gán nhãn outlier chỉ từ chênh lệch. |

![Hình 1. Hai cách giải thích cùng một quan sát (minh họa).](../figures/notebook/01_gia_thiet.png)

**Giới hạn nhận dạng.** Với $y=(0,6,0)^T$, tín hiệu thật có thể là $(0,0,0)^T$ với nhiễu ở giữa, hoặc chính $y$ không nhiễu. Không thể phân biệt chắc chắn chỉ từ quan sát. Tính duy nhất của nghiệm mô hình không đồng nghĩa nhận dạng đúng tín hiệu thật.
