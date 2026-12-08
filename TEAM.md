# LAB 21 · Nhóm

Tên nhóm: Cá nhân · Lớp: L3B · Repo: K5-L3B-Track3-Day21-TrieuTuanMinh-2A202604123-LoRASFT

| STT | Họ và tên | MSSV | Vai trò | Đã nộp link LMS |
|---|---|---|---|---|
| 1 | Triệu Tuấn Minh | 2A202604123 | Thành viên chính | có |


Nhóm 1 người chỉ cần điền dòng 1. Xoá các dòng không dùng.

# Cá nhân

Mỗi thành viên có một mục, đặt tên theo mẫu `## HoVaTen-MSSV` (không dấu).

## TrieuTuanMinh-2A202604123

- Checkpoint đã làm: CP1, CP2, CP3, CP4 hoàn tất; CP5 đang thực hiện.
- CP1–CP3: Hoàn thành mask audit, train LoRA trên dữ liệu LogiX và so sánh adapter với base trên dev set.
- CP4: Merge adapter `n21-lora`, export GGUF f16, Q8_0 và Q4_K_M; có chat template trong GGUF và đánh giá cùng 30 dev task IDs. Kết quả: HF trước export pass@k 1.0000; f16 và Q8_0 pass@k 0.9667 / pass1 0.9889; Q4_K_M pass@k 0.9000 / pass1 0.9333; format 1.0000 cho các bản. Kết quả được lưu trong `results/export.json` và các file `results/export-n21-*.json`.
- CP5: Tạo bộ dữ liệu đơn hàng tổng hợp và chia theo group thành 210 train / 30 dev; mask audit có 210 rows, 0 skipped, supervised share 30.84%. Đã train adapter `adapters/orders-lora` trên CPU (fp32), 27 steps, khoảng 22.9 phút. Metadata ở `adapters/orders-lora/train_meta.json`.
- CP5 còn lại: `results/free_check.json` hiện ghi `bench` và `overlap` là null; chưa có kết quả compare/export cho adapter đơn hàng trong `results/`. Cần chạy audit overlap với dev set, compare và export trên benchmark này rồi cập nhật kết quả.
- Đóng góp: 100%


