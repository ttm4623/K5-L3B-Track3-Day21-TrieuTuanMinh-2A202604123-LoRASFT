<!-- auto --> (bước 1 tự sinh file này; viết phần nhận xét của bạn ở cuối rồi xoá dòng auto)
# Mask audit · A-0002 · decision 3/4

Người dùng: Lo lx-0260 bi tre, doi sang xe khac phu hop giup toi.

## Phần được tính loss (37 / 1194 token)

```text
<tool_call>
{"name": "assign_vehicle", "arguments": {"shipment_id": "LX-0260", "vehicle_id": "XL-89"}}
</tool_call><|im_end|>
```

## Phần bị loại khỏi loss (trích)

```text
"customer_id": "C-002", "origin_hub": "CT1", "dest_city": "Cần Thơ", "status": "in_transit", "cold_chain": 0, "weight_kg": 1800, "promised_date": "2027-03-13", "vehicle_id": "XL-90"}
</tool_response><|im_end|>
<|im_start|>assistant
<tool_call>
{"name": "find_vehicles", "arguments": {"hub": "CT1", "vehicle_type": "truck", "min_capacity_kg": 1800}}
</tool_call><|im_end|>
<|im_start|>user
<tool_response>
[{"vehicle_id": "XL-89", "type": "truck", "capacity_kg": 3000}, {"vehicle_id": "XL-87", "type": "truck", "capacity_kg": 5000}]
</tool_response><|im_end|>
<|im_start|>assistant
<think>

</think>


```

| Kiểm tra | Kết quả |
|---|---|
| Tool result có bị tính loss không | False |
| Prompt lúc inference là prefix của text training | True |
| Số token supervised theo mode | {'decision': 37, 'all-assistant': 106, 'everything': 1194} |
| Render cả trajectory: số lượt có prefix đúng | 1/4 |

## Nhận xét của bạn

Ở ví dụ A-0002, mask decision chỉ tính loss trên quyết định gọi tool cuối (assign_vehicle) và token kết thúc: 37/1194 token, khoảng 3,1%. Phần prompt, các lượt gọi tool trước đó, <think> và đặc biệt là tool_response chỉ làm ngữ cảnh; không tính loss trên kết quả tool vì đó là dữ liệu môi trường trả về, không phải nội dung model cần tự tạo. Nếu dùng everything, loss sẽ tính trên cả 1194 token, kể cả tool result, khiến model có thể học bắt chước hoặc tự bịa dữ liệu quan sát thay vì chỉ học quyết định. Prompt inference khớp prefix cho decision đang kiểm tra, nhưng bảng cho thấy chỉ 1/4 lượt trong toàn trajectory khớp, nên cần lưu ý khi áp dụng cho các lượt trước.
