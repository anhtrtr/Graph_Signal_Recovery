# Phiên bản dữ liệu và phạm vi bản nhập

## Hai nguồn được giữ riêng

| Nguồn | Vị trí mới | Loader |
|---|---|---|
| Ba file ban đầu của repo nhóm | `assignment/` | Tra cứu trực tiếp MSSV trong danh sách case; MSSV không tồn tại sẽ báo lỗi |
| Gói bài làm của Dương Lễ | `contributions/2470102_duong_le/` | Bản MSSV_MODULO; giữ case trùng ID, ánh xạ MSSV số bằng modulo, MSSV khác bằng SHA-256 |

Khi nhập project, hai file JSON bằng nhau sau khi phân tích: cùng phiên bản `CST-GRAPH-V1` và cùng 100 case. Hai file khác cách định dạng; hướng dẫn và loader đi kèm cũng khác nhau. Giữ nguyên hai file và hướng dẫn đi kèm để bảo toàn nguồn. Không coi loader modulo là thay đổi đã được nhóm/giảng viên xác nhận cho bài cuối chỉ dựa trên việc nó có trong đóng góp.

Hai notebook đóng góp được sao chép nguyên vẹn, kể cả output và hình nhúng. `public_cases.json` được đặt cạnh chúng để giữ đường dẫn gốc. Ba file trong `assignment/` chỉ được chuyển vị trí, không chỉnh nội dung.

## Tích hợp phần 1–2

Minh Điềm (2670269) bổ sung phân tích case 20260003 và biến thể M1 đồng đều. Báo cáo chung giữ M1 có trọng số làm mốc để phần 3 dùng đúng solver và các kết quả tham khảo hiện có. [Đóng góp của Minh Điềm](../contributions/2670269_minh_diem/README.md) · [Công thức bàn giao](../reports/02_models/report.md)

## Phạm vi bản nhập ban đầu

Tên và MSSV lấy từ notebook tham khảo: **Dương Lễ — 2470102**. Người dùng xác nhận đã làm phần 1–2 và đề xuất mô hình. Tài liệu V2.7 cũng có phần 3–4 nhưng ghi rõ là phương án tham khảo. Vì vậy chưa ghi nhận phần 3–4 là bài hoàn thành chính thức của thành viên phụ trách phần đó.

Case tham khảo dùng `2470102 → 20260003` gồm 32 đỉnh, 77 cạnh. Việc chạy case này không chọn MSSV đại diện cho nhóm. Danh sách mẫu trong notebook đề và danh sách một người trong notebook tham khảo đều chưa phải danh sách nhóm đầy đủ.

## Tái lập được gì từ các file hiện có?

- `scripts/run_reference.py` chạy bốn solver, kiểm tra điều kiện số, ví dụ ba đỉnh, trường hợp lambda bằng 0 và đối chứng GD cho M1; tạo lại JSON, CSV so sánh và bốn hình `08`–`11`.
- Bảng nhiệt Huber được dựng lại từ `results/TRAIN_GRID.csv` đã lưu.
- `TRAIN_GRID.csv` và `TEST_RESULTS.csv` là kết quả mô phỏng cũ đi kèm. Gói hiện tại không có chương trình sinh toàn bộ mô phỏng đó, nên không mô tả lệnh chạy case tham khảo là tái lập toàn bộ nghiên cứu TRAIN/TEST.
- Báo cáo có nhắc hồ sơ V2.1/V2.3/V2.4 và `MUC_3_4_THAM_KHAO.md`; các tài liệu này không có trong thư mục nguồn được cung cấp. Bản nhập không tự tạo lại chúng.

## Các thay đổi phục vụ tổ chức

Toàn bộ 17 file nguồn có ánh xạ trong [COPY_MANIFEST.json](../contributions/2470102_duong_le/COPY_MANIFEST.json). File `scripts/run_reference.py` chỉ được đổi đường dẫn dữ liệu, mã nguồn và kết quả để phù hợp vị trí mới; thuật toán và kiểm tra số giữ nguyên. Các file nguồn còn lại giữ nguyên byte khi sao chép.

Ngoài bản sao, project có các README hướng dẫn và ba bản đọc Markdown trích Mục VI của notebook tham khảo. Bốn attachment PNG trong cell ấy được xuất riêng để các đường dẫn hình hoạt động trên GitHub. Bản notebook vẫn chứa các attachment gốc.

Không tự xuất `submission_*.csv`, chọn `FINAL_MODEL`, hoặc điền danh sách MSSV còn thiếu trong lần tổ chức này. Chỗ hoàn thiện bài nộp nằm ở [submission/](../submission/README.md).
