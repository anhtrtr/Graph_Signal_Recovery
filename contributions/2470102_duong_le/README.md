# Dương Lễ — MSSV 2470102

**Đã thực hiện phần 1–2:** giả thiết về tín hiệu, nhiễu, đồ thị và xây dựng hàm mục tiêu. Đề xuất M1 L2–Laplacian làm baseline, M3 Huber–Laplacian làm ứng viên thảo luận, M2 L1–Laplacian và M4 L2–Graph TV làm đối chứng.

Phần 3–4 có trong tài liệu V2.7, notebook chạy thử và mã đi kèm là **tham khảo để bàn giao**, chờ nhóm lựa chọn và thành viên phụ trách hoàn thiện. Chưa chọn MSSV đại diện nhóm hoặc mô hình cuối cùng.

## Đọc nhanh trên GitHub

- [Phần 1 — Giả thiết](reports/01_assumptions.md).
- [Phần 2 — Hàm mục tiêu, tính chất và bằng chứng so sánh](reports/02_models.md).
- [Phần 3–4 — Phương pháp tối ưu và thực nghiệm tham khảo](reports/03_04_reference.md).

Ba bản Markdown trích nội dung Mục VI của notebook tham khảo. Bốn hình đính kèm được xuất sang `figures/notebook/` để GitHub hiển thị; nội dung và hình nhúng trong notebook gốc vẫn được giữ nguyên.

## Tài liệu và mã đầy đủ

| Nhóm nội dung | File / thư mục | Vai trò |
|---|---|---|
| Báo cáo Word | [CO5098_MASTER_MUC_1_4_V2.7_THAM_KHAO.docx](reports/CO5098_MASTER_MUC_1_4_V2.7_THAM_KHAO.docx) | Phần 1–2 và đề xuất tích hợp 3–4 |
| Slide | [CO5098_MASTER_MUC_1_4_19_SLIDE_V2.7.pptx](slides/CO5098_MASTER_MUC_1_4_19_SLIDE_V2.7.pptx) | 19 slide trình bày |
| Notebook mẫu modulo | [Student_Graph_Signal_Assignment_MSSV_MODULO.ipynb](notebooks/Student_Graph_Signal_Assignment_MSSV_MODULO.ipynb) | Mẫu có loader modulo; Mục VI/VII còn chờ điền |
| Notebook đã chạy | [REFERENCE_RUN_2470102_DO_NOT_SUBMIT.ipynb](notebooks/REFERENCE_RUN_2470102_DO_NOT_SUBMIT.ipynb) | Thuyết minh 1–4, code và output tham khảo; chưa phải bài nộp |
| Dữ liệu và hướng dẫn | [public_cases.json](notebooks/public_cases.json), [README_for_Students.md](notebooks/README_for_Students.md) | Phiên bản đi kèm notebook modulo |
| Loader | [SOURCE_LOADER.py](src/SOURCE_LOADER.py) | Gán MSSV tất định và đọc đồ thị |
| Solver | [solver_reference.py](src/solver_reference.py) | M1 giải hệ; M3 GD; M2/M4 ADMM |
| Chạy lại | [run_reference.py](scripts/run_reference.py) | Kiểm tra số, xuất kết quả và bốn hình |
| Kết quả case | [REFERENCE_RESULTS.json](results/REFERENCE_RESULTS.json), [bảng dự đoán tham khảo](results/REFERENCE_PREDICTIONS_NOT_SUBMISSION.csv) | Case 20260003; không có ground truth |
| Mô phỏng đã lưu | [TRAIN_GRID.csv](results/TRAIN_GRID.csv), [TEST_RESULTS.csv](results/TEST_RESULTS.csv) | Kết quả nghiên cứu V2.1; không phải điểm chấm |
| Hình | [figures/](figures/) | Đồ thị, tín hiệu, hội tụ, heatmap và hình trích notebook |

## Cách chạy

Cài [requirements.txt](../../requirements.txt), rồi từ thư mục gốc repo:

```powershell
python contributions/2470102_duong_le/scripts/run_reference.py
```

Script tìm các đầu vào theo vị trí của chính nó, ghi đè các kết quả tham khảo `REFERENCE_RESULTS.json`, `REFERENCE_PREDICTIONS_NOT_SUBMISSION.csv` và bốn hình `08`–`11`. `TRAIN_GRID.csv` và `TEST_RESULTS.csv` được giữ làm bằng chứng đã lưu; script hiện có không sinh lại hai bảng này.

Notebook cần chạy với thư mục làm việc là `contributions/2470102_duong_le/notebooks/`, nơi có `public_cases.json`. Notebook tham khảo đang dùng MSSV 2470102 chỉ để kiểm tra, không phải danh sách nhóm; `FINAL_MODEL = None` và chưa gọi xuất CSV nộp.

## Bàn giao

| Đầu việc | Thành viên tiếp theo cần làm |
|---|---|
| Phần 1–2 | Đọc và phản biện các giả thiết, quy ước trọng số và lựa chọn objective |
| Phần 3 | Chọn solver và tham số cho mô hình nhóm thống nhất; giải thích bước cập nhật và tiêu chí dừng |
| Phần 4 | Thực nghiệm trên dữ liệu nhóm, trực quan hóa và phân tích giới hạn |
| Tích hợp | Điền đủ MSSV, chọn đúng một đại diện, tích hợp notebook và tạo CSV bốn cột |

Chưa có danh sách thành viên đầy đủ, đại diện và cấu hình chính thức. Các tài liệu cũ V2.1/V2.3/V2.4 và `MUC_3_4_THAM_KHAO.md` được nhắc trong báo cáo nhưng không có trong thư mục nguồn; bản nhập này chỉ bao gồm tài liệu thực sự được cung cấp. Xem [lưu ý tích hợp](../../docs/INTEGRATION_NOTES.md).

## Nguồn và kiểm tra bản sao

Nguồn: `Student_Graph_Signal_Assignment_MSSV_MODULO/`. Toàn bộ **17 file nguồn** đã được đưa vào các thư mục tương ứng. [COPY_MANIFEST.json](COPY_MANIFEST.json) liệt kê đường dẫn nguồn, đường dẫn mới, SHA-256 và thay đổi nếu có.

Hai notebook, Word, slide, loader, solver, dữ liệu, các bảng kết quả và hình gốc được sao chép nguyên nội dung. Chỉ `scripts/run_reference.py` được điều chỉnh đường dẫn import/đọc/ghi cho cấu trúc mới; thuật toán và phép kiểm tra số giữ nguyên. Thư mục nguồn bên ngoài repo nhóm được giữ nguyên.
