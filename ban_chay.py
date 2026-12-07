def sort_key(item):
    """Khóa xếp hạng: sold giảm dần (-sold), bằng nhau thì original_index tăng dần."""
    return (-item["sold"], item["original_index"])


def top_k_v1(sales, k):
    """
    Ý tưởng: Tạo bản sao có gắn chỉ số vị trí gốc (không làm đổi list sales gốc),
    sắp xếp toàn bộ theo số lượng bán giảm dần (bằng nhau thì vị trí đứng trước
    xếp trên), rồi lấy tối đa k sản phẩm đầu tiên.
    Độ phức tạp (n = len(sales), k là số lượng cần lấy):
    - Thời gian: O(n log n + k) (tức O(n log n) khi sắp xếp toàn bộ n phần tử).
    - Bộ nhớ phụ: O(n) vì tạo danh sách bản sao kích thước n.
    """
    if not sales or k <= 0:
        return []

    copied_items = []
    for original_index in range(len(sales)):
        item = sales[original_index]
        copied_items.append({
            "code": item["code"],
            "sold": item["sold"],
            "original_index": original_index,
        })

    copied_items.sort(key=sort_key)

    limit = min(k, len(copied_items))
    result = []
    for i in range(limit):
        current = copied_items[i]
        result.append((current["code"], current["sold"]))

    return result


def top_k_v2(sales, k):
    """
    Ý tưởng: Duyệt từng sản phẩm theo thứ tự đăng bán, chỉ giữ tối đa k ứng viên
    trong danh sách top_items. Nếu đã đủ k phần tử và phần tử hiện tại xếp hạng
    kém hơn (hoặc bằng nhưng đứng sau) phần tử cuối của top_items thì bỏ qua;
    ngược lại thì thêm vào, sắp xếp lại nhóm top_items và bỏ phần tử dư ở cuối.
    Độ phức tạp (n = len(sales), k là số lượng cần lấy):
    - Thời gian: O(n * k * log k) ở trường hợp xấu nhất (nhanh khi k nhỏ, chậm khi k lớn).
    - Bộ nhớ phụ: O(k) vì chỉ giữ tối đa k phần tử trong top_items.
    """
    if not sales or k <= 0:
        return []

    top_items = []

    for original_index in range(len(sales)):
        item = sales[original_index]
        entry = {
            "code": item["code"],
            "sold": item["sold"],
            "original_index": original_index,
        }

        if len(top_items) == k:
            last_item = top_items[-1]
            is_worse_or_later = (
                entry["sold"] < last_item["sold"]
                or (
                    entry["sold"] == last_item["sold"]
                    and entry["original_index"] > last_item["original_index"]
                )
            )
            if is_worse_or_later:
                continue

        top_items.append(entry)
        top_items.sort(key=sort_key)

        if len(top_items) > k:
            top_items.pop()

    result = []
    for item in top_items:
        result.append((item["code"], item["sold"]))

    return result


def top_message(sales, k):
    """
    Ý tưởng: Kiểm tra các trường hợp biên (k <= 0, sales rỗng), sau đó lấy danh
    sách top k bằng giải pháp đã chọn (top_k_v2, phù hợp khi k nhỏ như 3 hoặc 10
    và tiết kiệm bộ nhớ phụ O(k)) rồi ghép thành câu thông báo.
    Độ phức tạp (n = len(sales), k là số lượng cần lấy):
    - Thời gian: O(n * k * log k + m) với m = min(k, n).
    - Bộ nhớ phụ: O(k + m).
    """
    if k <= 0:
        return "Số sản phẩm cần xếp hạng phải lớn hơn 0."

    if not sales:
        return "Gian hàng chưa bán được sản phẩm nào."

    top_items = top_k_v2(sales, k)

    parts = []
    for code, sold in top_items:
        parts.append(f"{code} ({sold})")

    joined_items = ", ".join(parts)
    return f"Top {len(top_items)} bán chạy: {joined_items}"

