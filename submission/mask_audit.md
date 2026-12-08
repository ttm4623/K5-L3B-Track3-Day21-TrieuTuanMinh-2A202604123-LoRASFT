<!-- auto --> (bước 1 tự sinh file này; viết phần nhận xét của bạn ở cuối rồi xoá dòng auto)
# Mask audit · đường tự do · data/custom/train.jsonl · row ord-0000

## Phần được tính loss (37 / 122 token)

```text
{"san_pham": "giày chạy", "so_luong": 4, "tinh": "Hải Phòng", "giao_nhanh": false}<|im_end|>
```

## Phần chỉ là context (trích)

```text
<|im_start|>system
Trích đơn hàng từ tin nhắn thành đúng một JSON: {"san_pham": str, "so_luong": int, "tinh": str, "giao_nhanh": bool}. Không giải thích.<|im_end|>
<|im_start|>user
cho e đặt bốn cái giày chạy nha, địa chỉ Hải Phòng. giao thường là được<|im_end|>
<|im_start|>assistant
<think>

</think>



```

| Kiểm tra | Kết quả |
|---|---|
| examples → rows | 210 → 210 (mask last) |
| tokens per row (p50 / p95 / max) | 121 / 127 / 130 |
| supervised share of all tokens | 30.8% |
| rows skipped | 0 |
| this row: supervised tokens | 37 / 122 |
| tool results supervised? | False |

## Nhận xét của bạn

Ở ví dụ A-0002, mask decision chỉ tính loss trên quyết định gọi tool cuối (assign_vehicle) và token kết thúc: 37/1194 token, khoảng 3,1%. Phần prompt, các lượt gọi tool trước đó, <think> và đặc biệt là tool_response chỉ làm ngữ cảnh; không tính loss trên kết quả tool vì đó là dữ liệu môi trường trả về, không phải nội dung model cần tự tạo. Nếu dùng everything, loss sẽ tính trên cả 1194 token, kể cả tool result, khiến model có thể học bắt chước hoặc tự bịa dữ liệu quan sát thay vì chỉ học quyết định. Prompt inference khớp prefix cho decision đang kiểm tra, nhưng bảng cho thấy chỉ 1/4 lượt trong toàn trajectory khớp, nên cần lưu ý khi áp dụng cho các lượt trước.
