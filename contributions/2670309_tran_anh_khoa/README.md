# Trần Anh Khoa — MSSV 2670309

**Phụ trách:** Phần 3 (phương pháp tối ưu, chọn tham số, tiêu chí dừng/kiểm tra) và Phần 4 (thực nghiệm, trực quan hóa nghiệm, giới hạn mô hình) của Mục VI.

**Trạng thái:** đang thực hiện. Chưa có kết quả chính thức.

## Đầu vào sử dụng

- Phần 1–2 của [Dương Lễ — 2470102](../2470102_duong_le/README.md): giả thiết và các mô hình M1 L2–Laplacian, M2 L1–Laplacian, M3 Huber–Laplacian, M4 L2–Graph TV.
- Phương án tham khảo Phần 3–4 và [solver tham khảo](../2470102_duong_le/src/solver_reference.py) của Dương Lễ.
- Dữ liệu: [assignment/public_cases.json](../../assignment/public_cases.json) (`CST-GRAPH-V1`, 100 case).

## Kế hoạch

### Phần 3 — Tối ưu

- Solver cho từng mô hình kèm chứng nhận tối ưu: M1 giải hệ $(I+\lambda L)x=y$; M3 bằng IRLS, đối chứng với gradient descent; M2/M4 bằng ADMM.
- Chọn tham số theo từng case không cần `x_true`: GCV cho M1, che ngẫu nhiên một số đỉnh (masked-node validation), và $\delta$ tỉ lệ với độ lệch nhiễu ước lượng bằng MAD.
- Tiêu chí dừng, giới hạn vòng lặp và chi phí tính toán.

### Phần 4 — Thực nghiệm

- Mô phỏng tái lập được (có seed). Mức nhiễu, độ trơn và tỉ lệ outlier được hiệu chỉnh theo thống kê của dữ liệu thật: variogram gộp 100 case cho nugget ≈ 0,75, tức độ lệch nhiễu ≈ 0,85.
- So sánh tham số toàn cục với tham số chọn theo từng case; trực quan hóa nghiệm trên đồ thị của nhóm; phân tích giới hạn.

## Cấu trúc dự kiến

```text
2670309_tran_anh_khoa/
├── src/        # solver và chọn tham số (tích hợp vào src/graph_signal_recovery/ sau khi nhóm thống nhất)
├── scripts/    # script chạy mô phỏng và case nhóm
├── results/    # bảng kết quả
├── figures/    # hình
└── reports/    # 03_optimization.md, 04_experiments.md
```

## Cách chạy

Từ thư mục gốc repo, sau khi cài [requirements.txt](../../requirements.txt) vào `.venv`. Sẽ cập nhật khi có script.
