# Minh Điềm · Căn cứ thực nghiệm cho phần 1

Câu hỏi đầu tiên là liệu một số đo ở cảm biến bên cạnh có ích khi ta ước lượng giá trị ở cảm biến đang xét. Với case 20260003, lấy chênh lệch tuyệt đối giữa hai số đo trên từng cặp đỉnh. Trung bình trên 77 cặp nối cạnh là 0,725, trên 419 cặp ngoài cạnh là 1,285. Vì cạnh thường ngắn hơn, so lại trong dải khoảng cách 0,195–0,264. Khi đó, 25 cạnh cho mức 0,768 và 34 cặp ngoài cạnh cho mức 0,959. Kết quả ủng hộ tham khảo hàng xóm nhưng chưa tách được ảnh hưởng của khoảng cách và việc có cạnh.

Câu hỏi thứ hai là hai đầu của **cạnh có trọng số lớn hơn** có cho số đo gần nhau hơn hay không. Trên riêng 77 cạnh, thứ hạng trọng số đảo ngược thứ hạng chiều dài (−1,000). Quan hệ giữa thứ hạng trọng số và thứ hạng chênh lệch số đo lại rất yếu (−0,039). Vì thế có thể dùng trọng số như quy ước mô hình và so sánh với trường hợp mỗi cạnh có hệ số bằng 1. Số liệu này chưa đo được độ chính xác khôi phục của hai cách.

Một lần đo ở mỗi đỉnh cũng chưa cho biết cảm biến có thiên lệch chung hay nhiễu có tâm bằng 0. Đỉnh 11 lệch khỏi trung vị của bốn hàng xóm khoảng −1,399. Sai số đo và thay đổi thật tại vị trí đó đều có thể giải thích kết quả. Khi tích hợp, giữ số đo làm điểm neo cho nghiệm và tránh gán nhãn đỉnh lỗi.

[Bảng, hình và mã phân tích](../../../experiments/observed_data_analysis/README.md) · [Phân tích đầy đủ trong báo cáo nhóm](../../../reports/01_assumptions/report.md)
