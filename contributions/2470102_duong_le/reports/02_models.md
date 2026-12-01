> Dương Lễ · MSSV 2470102. Trích nguyên nội dung từ Mục VI của [notebook tham khảo](../notebooks/REFERENCE_RUN_2470102_DO_NOT_SUBMIT.ipynb); chỉ điều chỉnh cấp tiêu đề và đường dẫn hình để đọc trên GitHub. Chưa phải quyết định cuối cùng của nhóm.

# 2. Hàm mục tiêu và căn cứ lựa chọn

## 2.1. Mô hình cơ sở M1 — L2–Laplacian

Đặt $r_i=x_i-y_i$, $W=W^T$, $d_i=\sum_j w_{ij}$, $D=\operatorname{diag}(d_i)$, $L=D-W$. Fidelity bình phương không âm, không triệt tiêu sai số trái dấu, khả vi và lồi nghiêm ngặt. Nếu nhiễu Gaussian iid cùng phương sai $\sigma^2$, âm log-likelihood bỏ hằng số là $\|x-y\|_2^2/(2\sigma^2)$; vì vậy L2 là lựa chọn có cơ sở trong giả thiết lý tưởng ấy. Không tối ưu trực tiếp RMSE chấm bài vì không có $x^\star$.

Với mỗi cạnh vô hướng đếm một lần, từ tính đối xứng của $W$:

$$x^TLx=\sum_i d_i x_i^2-\sum_{i,j}w_{ij}x_ix_j=\frac12\sum_{i,j}w_{ij}(x_i-x_j)^2$$
$$=\sum_{\{i,j\}\in E} w_{ij}(x_i-x_j)^2\ge 0.$$

Do đó $L$ bán xác định dương; penalty tăng theo chênh lệch và trọng số, không kéo mọi giá trị về 0 như $\|x\|^2$. Hai yêu cầu H1 và H2–H3 dẫn đến:

$$J_1(x)=\frac12\|x-y\|_2^2+\frac\lambda2 x^TLx,\quad \lambda\ge0.$$

![Hình 2. Fidelity và độ trơn trên đồ thị.](../figures/notebook/02_ham_muc_tieu.png)

Hệ số 1/2 đơn giản hóa đạo hàm; không đổi chuẩn hóa mà giữ nguyên $\lambda$. $\lambda=0$ cho $\hat x=y$; tăng $\lambda$ làm năng lượng cạnh không tăng, nhưng có thể gây oversmoothing. Trên đồ thị liên thông, nghiệm M1 tiến về trung bình $y$ khi $\lambda\to\infty$.

$$\nabla J_1=x-y+\lambda Lx,\qquad \nabla^2J_1=I+\lambda L.$$

Với $z\ne0$, $z^T(I+\lambda L)z=\|z\|_2^2+\lambda z^TLz>0$. Vì vậy nghiệm duy nhất thỏa $(I+\lambda L)\hat x=y$. Đây là cầu nối sang Mục 3, không phải giá trị tham số đã chốt.

## 2.2. Các hàm đối chứng và điều kiện tối ưu

**M2 — L1–Laplacian:** $J_2(x)=\|x-y\|_1+(\lambda/2)x^TLx$. Nếu nhiễu Laplace iid cùng tỷ lệ, âm log-likelihood tỉ lệ với L1. Mức phạt tuyến tính và dưới đạo hàm bị chặn, hạn chế ảnh hưởng sai số lớn; không khả vi tại 0. Điều kiện $0\in\partial\|x-y\|_1+\lambda Lx$.

**M3 — Huber–Laplacian:** $J_3(x)=\sum_i\rho_\delta(r_i)+(\lambda/2)x^TLx$, $\delta>0$.

$$\rho_\delta(r)=\begin{cases}\frac12r^2,& |r|\le\delta,\\ \delta|r|-\frac12\delta^2,& |r|>\delta.\end{cases}$$

Huber trùng L2 ở lõi và tăng tuyến tính ở đuôi; đạo hàm $\psi_\delta(r)=\operatorname{clip}(r,-\delta,\delta)$, điều kiện tối ưu $\psi_\delta(x-y)+\lambda Lx=0$. Có thêm tham số $\delta$ và không luôn có nghiệm duy nhất, tương tự M2. Không thay fidelity Huber bằng sai số bình phương khi giải.

**M4 — L2–Graph TV:** $J_4(x)=\frac12\|x-y\|_2^2+\lambda\sum_{\{i,j\}\in E}w_{ij}|x_i-x_j|$. Phạt tuyến tính hiệu cạnh, có tiềm năng giữ biên thật, nhưng fidelity L2 vẫn nhạy outlier. Đặt $B$ là ma trận liên thuộc có hướng quy ước, mỗi hàng một cạnh; $0\in x-y+\lambda B^T\operatorname{diag}(w)\partial\|Bx\|_1$.

![Hình 3. Loss và đạo hàm/dưới đạo hàm (δ = 1).](../figures/notebook/03_loss_dao_ham.png)

Cả bốn bài toán lồi, liên tục, coercive với $\lambda\ge0$ (Huber $\delta>0$), nên tồn tại nghiệm. M1, M4 lồi nghiêm ngặt nhờ fidelity L2; M2, M3 không được bảo đảm duy nhất nói chung. Huber, dưới đạo hàm và Graph TV là nội dung mở rộng đã được đồng ý nghiên cứu so sánh, không mặc định là kiến thức bắt buộc của CO5098.

## 2.3. Bằng chứng và quyết định đề nghị nhóm thống nhất

Nghiên cứu V2.1 dùng 16 đồ thị TRAIN và 16 đồ thị TEST khác nhau; 6 kịch bản trên mỗi đồ thị, tín hiệu thật và nhiễu tự sinh. V2.3 phân tích lại 96 tình huống TEST, không phải tập độc lập mới.

| Mô hình | RMSE TB | Trung vị | P90 | Vai trò đề xuất |
|---|---:|---:|---:|---|
| Quan sát $y$ | 0,8391 | 0,8994 | 1,5537 | Mốc so sánh |
| M1 L2 | 0,5945 | 0,5907 | 0,8477 | Baseline toán học |
| M2 L1 | 0,4718 | 0,4464 | 0,7927 | Đối chứng kháng outlier |
| M3 Huber | 0,4583 | 0,4565 | 0,7397 | Ưu tiên thảo luận |
| M4 TV | 0,7202 | 0,7182 | 1,0626 | Đối chứng về biên |

![Hình 4. Chênh lệch RMSE L1 − Huber theo kịch bản; dương là lợi thế Huber.](../figures/notebook/07_chenh_lech_kich_ban.png)

Huber thắng L1 ở 65/96 tình huống; mức chênh lệch RMSE trung bình chỉ 0,0135. L1 tốt hơn khi có 5 outlier; L2 tốt hơn trong Gaussian mạnh; giữ $y$ thắng cả bốn mô hình trên toàn bộ 16 tình huống không trơn. Kết quả phụ thuộc thiết kế mô phỏng, lưới tham số và tỉ trọng kịch bản; Huber có thêm tham số nên được thử nhiều cấu hình hơn. Không kết luận ưu thế phổ quát, không coi các tham số TRAIN là tham số chính thức hay RMSE mô phỏng là điểm LMS.

**Đề nghị:** giữ M1 làm baseline; trình nhóm cân nhắc M3 nếu giả thiết nhiễu hỗn hợp hợp lý, M2 làm đối chứng. Chỉ chốt một objective, solver và tham số sau khi nhóm thống nhất. Chi tiết chứng minh, ví dụ tay, toàn bộ 7 hình, dữ liệu và mã tái lập nằm trong hồ sơ V2.3 nguyên bản.

**Tài liệu nền:** Graph Application 1 (CO5098), §3.36 về ma trận kề; Charu C. Aggarwal, *Linear Algebra and Optimization for Machine Learning*, §4.6.2.1–2 về bài toán toàn phương/đạo hàm chuẩn bình phương, §4.7.1 về Tikhonov. Laplacian có trọng số và các loss đối chứng là phần vận dụng/mở rộng từ nền này; không phải đề đã quy định sẵn.
