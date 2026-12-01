# Graph Signal Recovery — CO5098

Project nhóm về khôi phục tín hiệu trên đồ thị cảm biến có nhiễu và có thể có outlier. Mục tiêu là ước lượng một giá trị `x_hat` cho mỗi đỉnh từ đồ thị có trọng số và quan sát `y`. Tín hiệu thật do giảng viên giữ kín để chấm RMSE.

## Đọc bài làm hiện có

**Dương Lễ — MSSV 2470102 đã thực hiện phần 1–2 và đề xuất các mô hình đối chứng.** Phần 3–4, solver và kết quả chạy kèm theo là phương án tham khảo để bàn giao. Nhóm chưa chốt danh sách MSSV, đại diện, mô hình hay tham số cuối cùng.

- [Phần 1: Giả thiết về tín hiệu, nhiễu và đồ thị](contributions/2470102_duong_le/reports/01_assumptions.md).
- [Phần 2: Hàm mục tiêu và căn cứ lựa chọn M1–M4](contributions/2470102_duong_le/reports/02_models.md).
- [Toàn bộ đóng góp: notebook, Word, slide, mã nguồn và kết quả](contributions/2470102_duong_le/README.md).
- [Phân chia công việc theo yêu cầu bài tập](docs/WORK_PLAN.md).

## Cấu trúc repository

```text
Graph_Signal_Recovery/
├── assignment/                   # Notebook, dữ liệu và hướng dẫn gốc của repo nhóm
├── contributions/                # Đóng góp theo từng thành viên
│   └── 2470102_duong_le/
│       ├── notebooks/            # Hai notebook + dữ liệu phiên bản MSSV_MODULO
│       ├── reports/              # Word gốc và bản Markdown để đọc trên GitHub
│       ├── slides/               # Slide PowerPoint gốc
│       ├── src/                  # Loader và solver tham khảo
│       ├── scripts/              # Script chạy lại case tham khảo
│       ├── results/              # TRAIN/TEST và kết quả đã lưu
│       ├── figures/              # Hình gốc + hình trích từ notebook
│       └── COPY_MANIFEST.json    # Ánh xạ đầy đủ 17 file nguồn và SHA-256
├── docs/                         # Phân công, quy trình đóng góp và lưu ý tích hợp
├── reports/                      # Chỗ tổng hợp báo cáo nhóm theo bốn phần
├── src/graph_signal_recovery/    # Chỗ phát triển mã dùng chung sau khi thống nhất
├── notebooks/                    # Chỗ tích hợp notebook làm việc của nhóm
├── experiments/                  # Chỗ lưu thí nghiệm mới của nhóm
├── submission/                   # Chỗ chuẩn bị bộ bài nộp cuối
├── requirements.txt
└── README.md
```

Các thư mục làm việc chung hiện có README mô tả đầu vào và đầu ra cần bổ sung; chúng chưa phải các phần đã hoàn thành. Mỗi thành viên thêm bài trong `contributions/<mssv>_<ten_khong_dau>/`, rồi tích hợp phần đã thống nhất vào khu vực chung. Xem [quy trình đóng góp](docs/CONTRIBUTING.md).

## Chạy phần tham khảo của Dương Lễ

Từ thư mục gốc repository, dùng Python và cài các thư viện:

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe contributions/2470102_duong_le/scripts/run_reference.py
```

Script chạy case tham khảo `2470102 → 20260003`, kiểm tra solver M1–M4 và ghi lại kết quả/hình trong thư mục đóng góp. Script dùng đường dẫn theo vị trí file nên có thể gọi từ thư mục khác. Nó sử dụng lại bảng TRAIN đã lưu để vẽ heatmap; không sinh lại toàn bộ mô phỏng TRAIN/TEST.

Để xem hoặc chạy notebook:

```powershell
.\.venv\Scripts\python.exe -m jupyterlab
```

Mở `contributions/2470102_duong_le/notebooks/REFERENCE_RUN_2470102_DO_NOT_SUBMIT.ipynb` với thư mục làm việc của kernel là thư mục chứa notebook. Dữ liệu tương ứng đã được đặt cạnh notebook. Notebook giữ `FINAL_MODEL = None` nên chưa tạo đáp án chính thức.

## Tích hợp và nộp bài

1. Đọc [notebook đề gốc](assignment/Student_Graph_Signal_Assignment.ipynb), nhất là Mục II và VIII.
2. Tổng hợp [bốn phần báo cáo](reports/README.md), thống nhất MSSV và phương pháp; bổ sung code chung và thực nghiệm nếu thực hiện.
3. Hoàn thiện một notebook nhóm và tạo CSV theo [hướng dẫn bộ bài nộp](submission/README.md).

Hai bản `public_cases.json` được giữ nguyên theo nguồn. Chúng có cùng nội dung JSON, gồm 100 case và phiên bản `CST-GRAPH-V1`, nhưng khác cách định dạng file. Loader trong đề gốc kiểm tra MSSV trực tiếp, còn bản đóng góp dùng ánh xạ modulo/SHA-256. Xem [lưu ý phiên bản và tích hợp](docs/INTEGRATION_NOTES.md) trước khi chọn bản dùng cho bài cuối.

`REFERENCE_PREDICTIONS_NOT_SUBMISSION.csv` chứa kết quả so sánh nhiều mô hình, không có định dạng CSV nộp bài. RMSE mô phỏng và độ lệch so với `y` không phải điểm chấm trên tín hiệu thật.
