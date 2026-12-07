# LAB 21 · Báo cáo

Nhóm: Triệu Tuấn Minh · Máy train: Colab Tesla T4 · Adapter: live (nhóm tự train)
Đường: LogiX · Model: Qwen/Qwen3-0.6B
Repo: K5-L3B-Track3-Day21-TrieuTuanMinh-2A202604123-LoRASFT · Thành viên và đóng góp: xem `TEAM.md`
Link adapter/GGUF: chưa có link chia sẻ · Công cụ AI: Copilot hỗ trợ hoàn thiện báo cáo

## 1 · Mask audit
Loss chỉ tính trên quyết định cuối của assistant (lệnh gọi tool và token kết thúc): 37/1194 token, khoảng 3,1%. Prompt và tool result bị loại vì là ngữ cảnh/kết quả từ môi trường, không phải nội dung model cần học để tự sinh. Prompt inference khớp prefix ở decision được audit; toàn trajectory chỉ khớp 1/4 lượt.

## 2 · Train
Config: r=16, α=32, all-linear, lr=2e-4, 1 epoch · 1.040 rows · 11,5 phút.
Loss ghi nhận giảm từ 0,6446 (step 5) xuống 0,0039 (step 130). Loss thấp cho thấy mô hình khớp dữ liệu train hơn, không chứng minh làm đúng task; đánh giá held-out ở CP3 mới dùng để so sánh.

## 3 · Base vs adapted trên cùng dev task IDs (k = 3)

| | prompt | pass^k | tokens / solved |
|---|---|---:|---:|
| base (prompt tốt nhất) | few | 0,3667 | 10.599 |
| adapted | zero | 1,0000 | 2.986 |
| regression: SQL | few → few | 0,1333 → 0,1333 | |

Kết luận: adapted vượt base few-shot trên tool contract và dùng ít token hơn mỗi task giải được; điểm SQL không đổi (delta 0). Kết quả chỉ trên dev benchmark này.

## 4 · Export — chưa hoàn tất CP4
| file / bản ghi kết quả | MB | pass^k |
|---|---:|---:|
| trước export (adapted HF) | — | 1,0000 |
| n21-f16.gguf (bản ghi trong `results/export-n21-f16.json`) | 1.198,2 | 0,9667 |
| n21-Q8_0.gguf (bản ghi trong `results/export-n21-Q8_0.json`) | 639,4 | 0,9667 |

Hai bản ghi export giảm pass^k 0,0333 so với adapted trước export. Chưa xác minh chat template bên trong GGUF, chưa có link chia sẻ; CP4 chưa hoàn tất (chưa tổng hợp `results/export.json` và kiểm tra template).

## 5 · Điều chúng tôi chưa chắc
Đánh giá có 30 dev task, k=3 và một seed; scorer theo contract có thể bỏ sót trường hợp ngoài benchmark. Kết quả export có một lần thử không đạt; chưa kiểm tra trên máy/backend khác hoặc xác nhận template GGUF.
