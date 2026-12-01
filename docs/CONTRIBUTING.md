# Cách đưa bài làm vào project

## Thêm đóng góp

1. Tạo nhánh cho công việc của mình, ví dụ `git switch -c feature/<mssv>-part-03`.
2. Thêm bài vào `contributions/<mssv>_<ten_khong_dau>/` theo [quy ước thư mục](../contributions/README.md). Không đưa môi trường Python, cache hoặc file tạm Office vào Git.
3. Viết README ghi người thực hiện, phần phụ trách, nội dung hoàn thành, cách chạy và điểm còn chờ nhóm thống nhất.
4. Nếu notebook cần dữ liệu cạnh nó, đặt đúng file đi kèm và ghi rõ phiên bản. Với script Python, nên tìm tài nguyên theo `Path(__file__)` để chạy được từ thư mục gốc.
5. Bổ sung dòng trong [danh sách đóng góp](../contributions/README.md) và cập nhật trạng thái trong [WORK_PLAN.md](WORK_PLAN.md).
6. Kiểm tra file và diff trước khi commit; mở pull request để nhóm cùng xem.

## Tích hợp phần đã thống nhất

| Loại nội dung | Đích dùng chung |
|---|---|
| Thuyết minh phần 1–4 | `reports/01_assumptions/` đến `reports/04_experiments/` |
| Code đọc dữ liệu, loss, solver, xuất CSV | `src/graph_signal_recovery/` |
| Notebook tích hợp đang làm | `notebooks/` |
| Cấu hình, kết quả và hình thực nghiệm mới | `experiments/<ten_thi_nghiem>/` |
| Tệp nộp đã kiểm tra | `submission/` |

Tham chiếu tác giả và đường dẫn đóng góp gốc khi dùng nội dung. Giữ `assignment/` làm bản đối chiếu đề được đưa vào repo ban đầu. Tách rõ kết quả mô phỏng có nhãn tự sinh, kiểm tra trên dữ liệu quan sát và bài nộp cuối.

Mỗi thực nghiệm mới nên có README nêu dữ liệu, mô hình, tham số, câu lệnh chạy, tiêu chí dừng, kết quả và hạn chế. Nếu không có `x_true`, không gọi độ lệch khỏi `y` là RMSE chấm bài.

## Rà soát trước khi đưa lên GitHub

```powershell
git status --short
git diff --stat
git diff --check
```

Các file Word, PowerPoint, PNG, notebook, CSV và JSON của bài làm được theo dõi trong Git. `requirements.txt` ghi các thư viện cần dùng; nó không thay thế bản khóa phiên bản của môi trường nghiên cứu gốc.
