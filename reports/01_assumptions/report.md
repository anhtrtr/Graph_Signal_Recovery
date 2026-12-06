# Phần 1. Dữ kiện và giả thiết cho case tham khảo 20260003

Các cảm biến có nối cạnh thường cho số đo gần nhau hơn. Điều này ủng hộ việc mượn thông tin từ hàng xóm khi khôi phục tín hiệu. Hai câu hỏi còn mở là tín hiệu thật có trơn qua từng cạnh hay không và sai lệch ở một cảm biến đến từ phép đo hay từ chính tín hiệu. Kết luận dưới đây chỉ áp dụng cho case 20260003 của bản tham khảo. Khi xác định được case nhóm, cần lặp lại phân tích. [Hồ sơ nguồn và cách tái lập](../../experiments/observed_data_analysis/README.md)

Dương Lễ đề xuất H1–H4. Minh Điềm đối chiếu từng giả thiết với dữ liệu quan sát của case tham khảo. [Giả thiết ban đầu](../../contributions/2470102_duong_le/reports/01_assumptions.md) · [Phần bổ sung của Minh Điềm](../../contributions/2670269_minh_diem/reports/01_evidence.md)

## Quan sát trên mạng cảm biến

Đề cung cấp đồ thị, tọa độ và một số đo $y_i$ cho mỗi đỉnh. Giá trị cần khôi phục $x_i^\star$ do giảng viên giữ kín. Trên 32 đỉnh của case này, $y$ nằm trong khoảng 16,605–20,344, trung bình 18,452, trung vị 18,390. Độ lệch chuẩn mẫu là 1,028, IQR là 1,664 và MAD là 0,882. Các con số mô tả tổng biến thiên giữa cảm biến. Đồ thị có 77 cạnh, mỗi đỉnh có 4–8 hàng xóm và tổng trọng số kề từ 2,864 đến 6,662. [Đề gốc](../../assignment/Student_Graph_Signal_Assignment.ipynb) · [Số liệu đầy đủ](../../experiments/observed_data_analysis/20260003.json)

Mỗi cặp đỉnh được đếm một lần. Đặt $a=|y_i-y_j|$, còn $d$ là khoảng cách giữa hai tọa độ.

| Cặp đỉnh, case 20260003 | Số cặp | Trung bình d | Trung bình a | Trung vị a | Trung bình a² | Trung vị a² |
|---|---:|---:|---:|---:|---:|---:|
| Có cạnh | 77 | 0,156 | 0,725 | 0,669 | 0,797 | 0,448 |
| Ngoài cạnh | 419 | 0,507 | 1,285 | 1,182 | 2,353 | 1,397 |
| Tất cả | 496 | 0,453 | 1,198 | 1,024 | 2,112 | 1,049 |

Khoảng cách và $a$ có tương quan hạng 0,435 trên tất cả cặp. Để xem mức tương đồng có thể do các cạnh ngắn hơn đến đâu, chia 77 cạnh thành ba nhóm chiều dài. Nhóm ngắn nhất có 26 cạnh và không có cặp ngoài cạnh trong cùng dải. Nhóm giữa có 26 cạnh nhưng chỉ ba cặp ngoài cạnh, với trung bình $a$ lần lượt là 0,672 và 1,408. Nhóm dài nhất (0,195–0,264) có 25 cạnh và 34 cặp ngoài cạnh, với trung bình 0,768 và 0,959. Chênh lệch ở nhóm cuối còn cùng chiều nhưng nhỏ hơn mức so sánh chung. Đây là đối chiếu theo khoảng rộng, các cặp lại dùng chung đỉnh. Từ đó chưa tách riêng được tác động của cạnh và vị trí.

Trên các cạnh, trọng số từ 0,620 đến 0,999. Thứ tự trọng số đảo ngược hoàn toàn thứ tự chiều dài (Spearman −1,000), trong khi tương quan giữa trọng số và $a$ chỉ là −0,039. Trong ba nhóm cạnh từ ngắn đến dài, các hệ số tương ứng là +0,110, −0,059 và −0,041. Trọng số phản ánh thứ tự gần xa rất rõ trong case này. Khả năng dùng nó để dự báo mức giống nhau của hai số đo ngay trên một cạnh còn yếu. [Hình và phương pháp](../../experiments/observed_data_analysis/README.md)

Đỉnh 11 tại (0,688; 0,308) có số đo 18,033, thấp hơn trung vị bốn hàng xóm 1,399 và thấp hơn trung bình lân cận 1,161. IQR của bốn hàng xóm là 0,402. Đỉnh 16 cũng thấp hơn trung vị năm hàng xóm 1,322, nhưng IQR lân cận tới 1,344. Hai độ lệch gần nhau xuất hiện trong hai vùng có độ phân tán khác nhau. Đây là lý do để xem cả vùng lân cận trước khi giải thích một điểm đo. Trên bản đồ có cụm số đo cao ở phía tọa độ thứ nhất lớn, tọa độ thứ hai nhỏ, đồng thời có các đỉnh lệch khỏi hàng xóm. Một ảnh chụp không gian chưa đủ xác định vị trí biên thật.

## Giả thiết dùng cho phần 2

| Phát biểu và quyết định | Căn cứ và cách giải thích khác | Hệ quả với mô hình nếu giả thiết sai |
|---|---|---|
| Viết $y_i=x_i^\star+\varepsilon_i$ để ký hiệu sai lệch. Giữ $y_i$ làm điểm neo cho $x_i$ ở mọi đỉnh. | Đề ghi có nhiễu đo. Với bất kỳ ứng viên $x$, ta đều có thể đặt $\varepsilon=y-x$. Một phép đo mỗi đỉnh chưa nhận dạng được tâm, phương sai, phân phối hoặc tính độc lập của nhiễu. | Nếu tất cả cảm biến cùng lệch một hằng số thì độ chênh trên cạnh không đổi. Mô hình bám $y$ sẽ giữ cả độ lệch chung. |
| Dùng tính trơn cục bộ như giả thiết mềm. | Trung bình và trung vị chênh lệch đều nhỏ hơn trên cạnh. Tuy nhiên, ngay trong nhóm cạnh ngắn nhất có cặp chênh tới 2,078. Xu thế theo tọa độ, biên thật hoặc nhiễu đều có thể góp phần. | Làm trơn quá mạnh sẽ san bằng biến thiên thật. Dữ liệu hiện tại chưa xác định tín hiệu biến thiên liên tục hay gồm nhiều vùng gần hằng. |
| Dùng thông tin có nối cạnh. Giữ cách tăng phạt theo độ lớn trọng số như một lựa chọn cần thêm căn cứ. | Trọng số xếp hạng khoảng cách nhưng gần như không có liên hệ đơn điệu với chênh lệch $y$ trên cạnh. Nhiễu có thể che mất liên hệ với $x^\star$. | Cho mọi cạnh cùng hệ số có thể bỏ sót khác biệt thật về độ liên kết. Dùng trọng số nguồn cũng có thể làm trơn quá mạnh qua một cạnh ngắn cắt biên. |
| Cho phép có sai lệch đo lớn và biên thật. Chưa xác định đỉnh nào là outlier. | Đề cho phép outlier. Đỉnh 11 khác hàng xóm, nhưng biến thiên cục bộ thật cũng giải thích được cùng quan sát. | Tin tuyệt đối một số đo lỗi có thể kéo lệch cả hàng xóm. Giảm ảnh hưởng của một số đo đúng có thể xóa cấu trúc thật. |

Phần 2 giữ M1 có trọng số của Dương Lễ làm mốc. Để kiểm tra riêng giả thiết H3, Minh Điềm đề xuất thêm M1 đồng đều, giữ nguyên số đo và tập cạnh nhưng đặt mọi hệ số cạnh bằng 1.

[Hàm mục tiêu suy ra từ các giả thiết](../02_models/report.md) · [Đối chiếu với bài của Dương Lễ](../../docs/REVIEW_PARTS_1_2.md)
