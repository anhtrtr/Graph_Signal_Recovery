> Dương Lễ · MSSV 2470102. Trích nguyên nội dung từ Mục VI của [notebook tham khảo](../notebooks/REFERENCE_RUN_2470102_DO_NOT_SUBMIT.ipynb); chỉ điều chỉnh cấp tiêu đề và đường dẫn hình để đọc trên GitHub. Chưa phải quyết định cuối cùng của nhóm.

### 3. Phương pháp tối ưu, lựa chọn tham số, tiêu chí dừng/kiểm tra (phương án tham khảo V2.7)

**M1 — giải hệ và đối chứng gradient.** Đặt $H=I+\lambda L$. H xác định dương nên giải $H\hat x=y$ bằng `solve`, không tính nghịch đảo. Gradient descent: $x^{k+1}=x^k-\alpha(Hx^k-y)$, $\alpha=1/\lambda_{\max}(H)$; kiểm tra residual tương đối $\|H\hat x-y\|_2/\max(1,\|y\|_2)\le10^{-10}$. Đối chứng GD dừng khi chuẩn vô cùng gradient không quá $10^{-8}$. Giải hệ dense tốn $O(n^3)$, lưu $O(n^2)$; nhân ma trận Laplacian thưa có thể thực hiện $O(n+|E|)$.

**M3 — Huber (ứng viên, chưa chốt).** Gradient $g(x)=\operatorname{clip}(x-y,-\delta,\delta)+\lambda Lx$. Clip là 1-Lipschitz, do đó gradient có hằng Lipschitz không vượt $C=1+\lambda\lambda_{\max}(L)$. Bắt đầu từ y, chọn $\alpha=1/C$, cập nhật $x^{k+1}=x^k-\alpha g(x^k)$. Với hàm lồi và gradient Lipschitz, bước này không làm tăng mục tiêu và gradient bằng 0 chứng nhận tối ưu toàn cục; không khẳng định nghiệm duy nhất. Dừng $\|g(x)\|_\infty\le10^{-8}$, giới hạn 20.000 vòng, không coi chạm giới hạn là hội tụ. Mỗi vòng dense $O(n^2)$; dùng L thưa có thể giảm còn $O(n+|E|)$.

**M2 và M4 — ADMM (mở rộng).** Viết $\min_x f(x)+h(Ax-b)$, đặt $z=Ax-b$. M2: $A=I,b=y,f=\lambda x^TLx/2,h=\|z\|_1$. M4: $A=B,b=0,f=\|x-y\|_2^2/2,h=\lambda\sum_e w_e|z_e|$. Với $f(x)=x^TQx/2-c^Tx$ (bỏ hằng số), $\rho=1$: 
$$ (Q+\rho A^TA)x^{k+1}=c+\rho A^T(b+z^k-u^k).$$
$$z^{k+1}=\operatorname{soft}_{t}(Ax^{k+1}-b+u^k),\quad u^{k+1}=u^k+Ax^{k+1}-b-z^{k+1}.$$
Soft-threshold: $\operatorname{soft}_t(v)=\operatorname{sign}(v)\max(|v|-t,0)$; M2 $t=1/\rho$, M4 $t_e=\lambda w_e/\rho$. Phân tích Cholesky ma trận cố định một lần; mỗi vòng giải tam giác và nhân ma trận. Kiểm tra $r_p=Ax-b-z$, $r_d=\rho A^T(z^k-z^{k-1})$, với $\epsilon_p=\sqrt{m}10^{-8}+10^{-7}\max(\|Ax-b\|,\|z\|)$ và $\epsilon_d=\sqrt{n}10^{-8}+10^{-7}\|\rho A^Tu\|$. Đồng thời kiểm tra $\|Qx-c+A^Tp\|_\infty\le10^{-5}$ và sai lệch $p=\rho u$ khỏi dưới đạo hàm $h(z)$ không quá $10^{-8}$. Đây là chứng nhận số gần đúng của bài toán tách, không phải chứng minh nghiệm đúng tuyệt đối. ADMM không yêu cầu J(x) giảm ở mọi vòng.

**Chọn tham số:** giữ tham số nghiên cứu TRAIN V2.1: M1 λ=.5; M2 λ=.5; M3 λ=.2, δ=.5; M4 λ=.5. TRAIN gồm 16 đồ thị × 6 tình huống tự sinh, TEST gồm 16 đồ thị khác × 6; lưới λ={0,.025,.05,.1,.2,.5,1,2,5}, δ={.25,.5,1,2} (λ=0 dùng raw). Chọn RMSE trung bình TRAIN trong cấu hình hội tụ, cố định trước TEST. Không chỉnh tham số theo x_true ẩn; không so trực tiếp J giữa các loss. Huber được nhiều cấu hình hơn do δ; đây là hạn chế. Nếu nhóm muốn hiệu chỉnh theo case, masked-node validation là một tiêu chí thay thế, không phải RMSE thật, phải loại y bị che khỏi fidelity. Không thực hiện hiệu chỉnh ấy tại đây.

### 4. Thực nghiệm, trực quan hóa nghiệm và giới hạn mô hình (phương án tham khảo V2.7)

**Hai loại bằng chứng.** TEST mô phỏng V2.1 có nhãn tự sinh: RMSE trung bình raw 0.8391; M1 0.5945; M2 0.4718; M3 0.4583; M4 0.7202. Đây là kết quả lưu từ nghiên cứu cũ, không phải tập test độc lập mới. Trên case quan sát của nguồn đề, x_true bị ẩn: chỉ báo độ lệch so với y, năng lượng cạnh, điều kiện tối ưu và hình trực quan; không gọi độ lệch khỏi y là RMSE chấm.

**Case kiểm tra riêng:** MSSV 2470102 ánh xạ 20260003 (32 đỉnh, 77 cạnh). Không phải đại diện nhóm được chốt. Bốn solver đạt điều kiện kiểm tra trên case này và đối chiếu ví dụ giải tay ba đỉnh. Hình động được tạo lại trong code Mục VII cho case thực tế đã nhập; màu nút sử dụng chung thang, đường nối theo node_id chỉ là thứ tự chỉ mục. Phân tích residual không xác định cảm biến lỗi; regularization quá mạnh làm mất biên thật. Huber là ứng viên vì kết quả trung bình, L1 đối chứng outlier và L2 baseline. Nhóm quyết định một mô hình cuối cùng, kiểm tra lại trên dữ liệu chính thức rồi mới gọi hàm CSV gốc.

**Chưa chốt:** MSSV đại diện, danh sách thành viên, mô hình, tham số và solver. Không tự động xuất CSV nộp. Các phần Mục 3–4 này là tài liệu kỹ thuật để đối chiếu với đóng góp của thành viên phụ trách.
