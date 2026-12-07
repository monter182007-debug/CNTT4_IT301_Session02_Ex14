from ban_chay import top_k_v1, top_k_v2, top_message
sample_sales = [
        {"code": "SP01", "sold": 95},
        {"code": "SP02", "sold": 40},
        {"code": "SP03", "sold": 120},
        {"code": "SP04", "sold": 7},
        {"code": "SP05", "sold": 95},
        {"code": "SP06", "sold": 60},
    ]

print(f"Top 3 (cách 1): {top_k_v1(sample_sales, 3)}")
print(f"Top 3 (cách 2): {top_k_v2(sample_sales, 3)}")
print(top_message(sample_sales, 3))
print(top_message(sample_sales, 10))
print(top_message(sample_sales, 0))
print(top_message([], 3))

original_codes = []
for item in sample_sales:
    original_codes.append(item["code"])
print(f"Thứ tự gốc giữ nguyên: {original_codes}")