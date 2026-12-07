# Phân tích và thiết kế giải pháp: Tìm Top k sản phẩm bán chạy

## 1. Phân tích Input / Output và các trường hợp biên (Edge Cases)

### Input

- `sales`: Danh sách (`list`) các sản phẩm theo thứ tự đăng bán, mỗi phần tử là một `dict` dạng `{"code": "SP03", "sold": 120}`.
- `k`: Số lượng sản phẩm cần lấy vào bảng xếp hạng (`int`).

### Quy tắc xếp hạng và ràng buộc

1. Sắp xếp theo `sold` **giảm dần**.
2. Nếu `sold` **bằng nhau**, sản phẩm đứng trước trong `sales` (chỉ số gốc nhỏ hơn) xếp trước.
3. **Không làm thay đổi thứ tự** của list `sales` gốc.

### Output và xử lý các bẫy dữ liệu

| Tình huống / Bẫy                                            | `top_k_v1(sales, k)` & `top_k_v2(sales, k)`                 | `top_message(sales, k)`                                 |
| :---------------------------------------------------------- | :---------------------------------------------------------- | :------------------------------------------------------ |
| **Bình thường** (`0 < k <= len(sales)`, `sales` không rỗng) | List gồm `k` tuple `(code, sold)` theo đúng thứ tự xếp hạng | `Top {k} bán chạy: SP03 (120), SP01 (95), ...`          |
| **Bẫy 1: Bán bằng nhau** (`SP01` và `SP05` cùng `95`)       | `('SP01', 95)` đứng trước `('SP05', 95)`                    | Giữ đúng thứ tự ưu tiên theo vị trí đăng bán            |
| **Bẫy 2: `k` lớn hơn số sản phẩm** (`k > len(sales)`)       | Trả về toàn bộ `n` sản phẩm đã xếp hạng                     | `Top {n} bán chạy: ...` (ghi đúng số sản phẩm thật `n`) |
| **Bẫy 3: `k` không dương** (`k <= 0`)                       | `[]`                                                        | `Số sản phẩm cần xếp hạng phải lớn hơn 0.`              |
| **Bẫy 4: Gian hàng chưa bán được gì** (`sales == []`)       | `[]`                                                        | `Gian hàng chưa bán được sản phẩm nào.`                 |
| **Bẫy 5: Bảo toàn list gốc**                                | Không mutate `sales`                                        | `sales` giữ nguyên thứ tự đăng bán ban đầu              |

---

## 2. Đề xuất giải pháp, minh họa ví dụ và mã giả

### Giải pháp 1: Sắp xếp toàn bộ (`top_k_v1`)

- **Ý tưởng:** Gán thêm chỉ số vị trí gốc cho từng sản phẩm và sắp xếp toàn bộ theo khóa `(-sold, original_index)` (hoặc dùng `sorted` ổn định theo `-sold`), sau đó cắt lấy tối đa `k` phần tử đầu. Cách này dễ đọc, tốn chi phí sắp xếp toàn bộ `n` phần tử kể cả khi `k` nhỏ, nhưng ổn định khi `k` lớn.
- **Minh họa trên ví dụ 6 sản phẩm (`SP01: 95, SP02: 40, SP03: 120, SP04: 7, SP05: 95, SP06: 60`), `k = 3`:**
  - Sau khi sắp xếp toàn bộ: `[('SP03', 120), ('SP01', 95), ('SP05', 95), ('SP06', 60), ('SP02', 40), ('SP04', 7)]`.
  - Lấy `3` phần tử đầu: `[('SP03', 120), ('SP01', 95), ('SP05', 95)]`.
- **Mã giả:**

```text
Hàm top_k_v1(sales, k):
    Nếu sales rỗng hoặc k <= 0:
        trả về []

    Tạo danh sách bản sao/mục có thông tin (sold, original_index, code) từ sales
    Sắp xếp danh sách theo sold giảm dần, nếu sold bằng nhau thì original_index tăng dần
    Lấy tối đa k phần tử đầu và chuyển thành list các tuple (code, sold)
    trả về kết quả
```

### Giải pháp 2: Duyệt 1 lượt giữ danh sách ứng viên Top k (`top_k_v2`)

- **Ý tưởng:** Duyệt qua từng sản phẩm trong `sales` và duy trì một danh sách `top_items` tối đa `k` phần tử đã xếp đúng thứ tự. Nếu `top_items` đã đủ `k` phần tử và sản phẩm hiện tại xếp hạng kém hơn (hoặc bằng nhưng đứng sau) phần tử cuối của `top_items` thì bỏ qua ngay; ngược lại thì chèn vào đúng vị trí và cắt bỏ phần tử thừa ở cuối. Cách này nhanh khi `k` nhỏ nhưng chậm dần khi `k` lớn.
- **Minh họa trên ví dụ 6 sản phẩm, `k = 3`:**
  - Xét `SP01 (95)` -> giữ `[('SP01', 95)]`
  - Xét `SP02 (40)` -> giữ `[('SP01', 95), ('SP02', 40)]`
  - Xét `SP03 (120)` -> giữ `[('SP03', 120), ('SP01', 95), ('SP02', 40)]`
  - Xét `SP04 (7)` -> kém hơn `SP02 (40)` (cuối list) nên bỏ qua
  - Xét `SP05 (95)` -> tốt hơn `SP02 (40)`, chèn sau `SP01 (95)` và loại `SP02 (40)` -> `[('SP03', 120), ('SP01', 95), ('SP05', 95)]`
  - Xét `SP06 (60)` -> kém hơn `SP05 (95)` (cuối list) nên bỏ qua
- **Mã giả:**

```text
Hàm top_k_v2(sales, k):
    Nếu sales rỗng hoặc k <= 0:
        trả về []

    Khởi tạo top_items = []
    Với mỗi (idx, item) trong sales (idx là vị trí bắt đầu từ 0):
        Nếu độ dài top_items == k và item kém hơn hoặc bằng phần tử cuối top_items:
            bỏ qua
        Chèn item vào top_items đúng vị trí theo quy tắc xếp hạng
        Nếu độ dài top_items > k:
            loại bỏ phần tử cuối cùng

    Chuyển top_items thành list các tuple (code, sold)
    trả về kết quả
```

---

## 3. Chạy tay trên 6 sản phẩm kịch bản chạy thử (`k = 3`)

Danh sách đầu vào:

1. `SP01`: `95`
2. `SP02`: `40`
3. `SP03`: `120`
4. `SP04`: `7`
5. `SP05`: `95`
6. `SP06`: `60`

### Chạy tay `top_k_v1` (Sắp xếp toàn bộ)

- Danh sách tạm sau khi gắn chỉ số gốc và sắp xếp theo `sold` giảm dần, `idx` tăng dần: `[('SP03', 120), ('SP01', 95), ('SP05', 95), ('SP06', 60), ('SP02', 40), ('SP04', 7)]`.
- Cắt 3 phần tử đầu: `[('SP03', 120), ('SP01', 95), ('SP05', 95)]`.

### Chạy tay `top_k_v2` (Duyệt giữ top 3)

| Bước | Sản phẩm xét   | Trạng thái `top_items` sau bước               | Nhận xét                                                   |
| :--: | :------------- | :-------------------------------------------- | :--------------------------------------------------------- |
|  1   | `SP01` (`95`)  | `[('SP01', 95)]`                              | Thêm sản phẩm đầu tiên                                     |
|  2   | `SP02` (`40`)  | `[('SP01', 95), ('SP02', 40)]`                | `40 < 95`, đứng sau `SP01`                                 |
|  3   | `SP03` (`120`) | `[('SP03', 120), ('SP01', 95), ('SP02', 40)]` | `120` cao nhất, đưa lên đầu                                |
|  4   | `SP04` (`7`)   | `[('SP03', 120), ('SP01', 95), ('SP02', 40)]` | Đã đủ 3 mục, `7 < 40` nên không vào                        |
|  5   | `SP05` (`95`)  | `[('SP03', 120), ('SP01', 95), ('SP05', 95)]` | `95 > 40`, xếp sau `SP01` (vì `SP01` trước), đẩy `SP02` ra |
|  6   | `SP06` (`60`)  | `[('SP03', 120), ('SP01', 95), ('SP05', 95)]` | Đã đủ 3 mục, `60 < 95` nên không vào                       |

---

## 4. Đo thời gian bằng `timeit` (`n = 200.000`)

- **Phiên bản Python:** `[Python 3.14.5]`
- **Máy đo (CPU / RAM / HĐH):** `[Intel(R) Core(TM) i7-8750H CPU @ 2.20GHz/16 GB RAM,/Windows 10 Pro]`

|   `n`   |  `k`  | `top_k_v1` (sắp xếp toàn bộ) | `top_k_v2` (duyệt giữ top `k`) |
| :-----: | :---: | :--------------------------: | :----------------------------: |
| 200.000 |   3   |        `[Điền số đo]`        |         `[Điền số đo]`         |
| 200.000 |  100  |        `[Điền số đo]`        |         `[Điền số đo]`         |
| 200.000 | 2.000 |        `[Điền số đo]`        |         `[Điền số đo]`         |

---

## 5. So sánh 5 tiêu chí và lựa chọn cho `top_message`

| Tiêu chí                             | Giải pháp 1 (`top_k_v1`)                             | Giải pháp 2 (`top_k_v2`)                                     |
| :----------------------------------- | :--------------------------------------------------- | :----------------------------------------------------------- |
| **Thời gian (Big-O)**                | $O(n \log n)$                                        | $O(n \cdot k)$ (trường hợp xấu nhất)                         |
| **Bộ nhớ phụ (Big-O)**               | $O(n)$                                               | $O(k)$                                                       |
| **Kết quả đo**                       | `[Nhận xét theo số đo thực tế với k = 3, 100, 2000]` | `[Nhận xét theo số đo thực tế với k = 3, 100, 2000]`         |
| **Độ dễ đọc và dễ bảo trì**          | Cao, dùng hàm sắp xếp có sẵn của Python, ngắn gọn    | Trung bình, có logic duy trì cửa sổ/danh sách kích thước `k` |
| **Mức phù hợp với bối cảnh của bài** | Ổn định khi `k` lớn, tốn bộ nhớ $O(n)$               | Rất lợi khi `k` nhỏ và cần tiết kiệm bộ nhớ phụ $O(k)$       |

### Lựa chọn giải pháp cho `top_message`

- **Giải pháp chọn:** `[Chọn top_k_v1 hoặc top_k_v2 dựa trên bảng so sánh và số đo của em]`
- **Lý do:** Đa số người bán chỉ xem `k = 3` hoặc `k = 10` (giá trị `k` rất nhỏ so với `n = 200.000`). Em hãy đối chiếu tốc độ đo thực tế ở `k = 3, 100, 2000` cùng độ phức tạp thời gian/bộ nhớ phụ và độ dễ bảo trì trong bảng trên để giải thích rõ lý do chọn của mình.
