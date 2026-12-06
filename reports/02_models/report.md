# Phần 2. Từ giả thiết đến hàm mục tiêu

Dương Lễ xây dựng M1–M4. Minh Điềm bổ sung căn cứ quan sát và biến thể M1 đồng đều để kiểm tra vai trò trọng số cạnh. **M1 có trọng số là mô hình mốc** khi bàn giao phần 3. Với case tham khảo 20260003, có lý do để dùng thông tin từ láng giềng. Mức cải thiện khi dùng trọng số và lựa chọn tốt nhất cho case nhóm còn để ngỏ. [Phần 1](../01_assumptions/report.md) · [Đóng góp của Dương Lễ](../../contributions/2470102_duong_le/reports/02_models.md) · [Đóng góp của Minh Điềm](../../contributions/2670269_minh_diem/reports/02_edge_weights.md)

## Hai yêu cầu đối với nghiệm

Tại mỗi cảm biến $i$, ta biết số đo $y_i$ và cần ước lượng $x_i$. Thay một số đo bằng một giá trị khác sẽ phát sinh chi phí. Chọn chi phí đối xứng quanh $y_i$ vì chưa có căn cứ ưu tiên sửa lên hay sửa xuống. Ví dụ, nếu đo được 18 thì sửa thành 17 hay 19 có cùng chi phí. Tâm của **chi phí sửa số đo** được chọn theo thiết kế. Tâm của **nhiễu đo thật** còn chưa biết.

Yêu cầu thứ hai là khuyến khích hai cảm biến nối cạnh nhận các giá trị gần nhau. Trung bình chênh lệch số đo trên cạnh và ngoài cạnh lần lượt là 0,725 và 1,285. Nếu buộc các hàng xóm quá giống nhau, một thay đổi thật như vùng nóng nằm cạnh vùng lạnh có thể bị san bằng. Vì vậy ta dùng một chi phí có thể điều chỉnh bằng $\lambda\ge0$. Miền nghiệm là $\mathbb R^n$ với một giá trị cho mỗi đỉnh.

## M1 có trọng số và biến thể đối chứng

Với $E$ là các cạnh được cấp, đặt $c_{ij}=w_{ij}$ **cho M1 gốc** và $c_{ij}=1$ **cho M1 đồng đều**. Cả hai dùng đúng một công thức và đếm mỗi cạnh vô hướng một lần:

$$\hat x=\arg\min_{x\in\mathbb R^n}\left[\frac12\sum_i(x_i-y_i)^2+
\frac{\lambda}{2}\sum_{\{i,j\}\in E}c_{ij}(x_i-x_j)^2\right].$$

M1 gốc dùng trọng số nguồn để quyết định mức phạt của từng cạnh. Đây là nội dung giả thiết H3. Dữ liệu cho thấy cạnh ngắn hơn luôn có trọng số lớn hơn trên case này, nhưng hệ số tương quan hạng giữa trọng số và chênh lệch số đo chỉ là −0,039. M1 đồng đều giúp kiểm tra quyết định dùng $w_{ij}$ bằng cách thay đúng một thành phần và giữ tập cạnh. Vì tín hiệu thật bị ẩn, hai nghiệm khác nhau chỉ cho thấy quyết định đó có ảnh hưởng đến đầu ra.

## Khi nào cần các cách phạt khác?

Đặt $r=x_i-y_i$ và $d=x_i-x_j$. M1–M4 là bốn phương án độc lập. Bảng cho chi phí tại từng đỉnh và cạnh trước khi nhân hệ số điều hòa $\lambda$ vào tổng chi phí cạnh.

| Phương án | Ở đỉnh | Ở cạnh | Câu hỏi khi so với M1 |
|---|---|---|---|
| M1 | $r^2/2$ | $w_{ij}d^2/2$ | Mốc với L2 và trọng số nguồn. |
| M2 | $\lvert r\rvert$ | $w_{ij}d^2/2$ | Nếu chi phí sửa số đo tăng tuyến tính, một số đo khác xa láng giềng còn kéo nghiệm mạnh đến đâu? |
| M3 | $\rho_\delta(r)$ | $w_{ij}d^2/2$ | Nếu chỉ giới hạn sức kéo khi độ lệch vượt ngưỡng thì nghiệm thay đổi thế nào? |
| M4 | $r^2/2$ | $w_{ij}\lvert d\rvert$ | Phạt tuyến tính chênh lệch giữa hai đỉnh có giúp giữ những thay đổi lớn thật sự giữa các vùng không? |

L2 tăng chi phí ngày càng nhanh khi sửa một số đo xa hơn. L1 tăng cùng một lượng cho mỗi đơn vị sửa thêm theo cùng hướng. Huber dùng $\rho_\delta(r)=r^2/2$ khi $|r|\le\delta$ và $\delta|r|-\delta^2/2$ khi vượt ngưỡng. Ngưỡng $\delta>0$ có đơn vị của số đo. Các cách phạt này thể hiện ba mức độ tin vào quan sát có độ lệch lớn. Dữ liệu hiện tại chưa xác định phân phối nhiễu để xếp hạng chúng. Kết quả TRAIN/TEST của Dương Lễ dùng tín hiệu chuẩn tự sinh và thuộc phần thực nghiệm.

## Kiểm tra công thức và bàn giao

Lập ma trận đối xứng $C$ từ các hệ số $c_{ij}$, bằng 0 ngoài cạnh. Đặt $D_{ii}=\sum_j c_{ij}$, $D$ là ma trận chéo, và $L=D-C$. Khi dùng trọng số nguồn gọi ma trận này là $L_W$, khi dùng hệ số 1 gọi là $L_0$. Với cả hai, $x^TLx=\sum_{\{i,j\}\in E}c_{ij}(x_i-x_j)^2\ge0$. Đạo hàm của M1 là $x-y+\lambda Lx$. Với $z\ne0$, $z^T(I+\lambda L)z=\|z\|^2+\lambda z^TLz>0$. Vì thế hệ $(I+\lambda L)\hat x=y$ có nghiệm tối ưu duy nhất.

- Với $\lambda=0$, nghiệm bằng số đo. Trên đồ thị liên thông, khi $\lambda$ tăng đến vô hạn, các thành phần ứng với trị riêng $\mu>0$ bị giảm theo $1/(1+\lambda\mu)$ và nghiệm tiến về trung bình của $y$. Vì $L\mathbf1=0$, tín hiệu hằng được giữ nguyên và dịch toàn bộ số đo cùng một lượng sẽ dịch nghiệm tương ứng.
- Khi đổi đơn vị tín hiệu bằng hệ số $a\ne0$, cả hai tổng bình phương nhân $a^2$, nên M1 giữ nguyên $\lambda$. Với Huber, $\delta$ cần nhân $|a|$. Trong M1 đồng đều, $\lambda$ không có đơn vị. Trong M1 có trọng số, tích $\lambda w_{ij}$ phải không có đơn vị. Nhân mọi trọng số với $c>0$ thì chia $\lambda$ cho $c$ để giữ nguyên nghiệm. Nếu đổi cả hai tổng thành trung bình theo đỉnh và theo cạnh, hệ số trong công thức mới là $\lambda |E|/n$.
- Mã tham khảo và cột M1 trong kết quả đã lưu dùng $L_W$. Phần 3 có thể dùng ngay nhánh giải hệ này. Muốn khảo sát biến thể, truyền riêng $L_0$ cho lần giải đối chứng và ghi kết quả dưới tên **M1 đồng đều**. Với ma trận liên thuộc $B$ có một hàng cho mỗi cạnh, $L_W=B^T\operatorname{diag}(w)B$ và $L_0=B^TB$.
- Phần 4 cần ghi case, cách dùng trọng số và $\lambda$ cho từng nghiệm. Giữ cùng $\lambda$ đo ảnh hưởng tổng hợp của việc thay $w$ bằng 1, gồm cả thay đổi tổng mức phạt. Độ lệch khỏi $y$ hoặc giữa hai nghiệm mô tả lượng điều chỉnh. Sai số khôi phục cần tín hiệu thật để đánh giá.

[Solver tham khảo](../../contributions/2470102_duong_le/src/solver_reference.py) · [Nhật ký phản biện](../../docs/REVIEW_PARTS_1_2.md)
