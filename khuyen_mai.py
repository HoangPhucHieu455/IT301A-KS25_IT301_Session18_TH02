"""Bảng giá khuyến mãi cuối tuần của Co.opmart: xếp giá tăng dần bằng Merge sort tự viết trên list mới."""


def make_items():
    """Có sẵn. Dữ liệu mẫu: list các cặp (tên sản phẩm, giá khuyến mãi đồng) theo thứ tự ngành hàng gửi lên."""
    return [("Sữa tươi 1L", 32000), ("Gạo ST25 5kg", 165000), ("Nước mắm 500ml", 39000),
            ("Dầu ăn 1L", 52000), ("Mì gói thùng", 105000), ("Bánh quy", 39000)]


def _parse_int_in_range(text, min_val, max_val, error_msg):
    """Chuyển text sang số nguyên trong [min_val, max_val]; sai thì báo ValueError(error_msg)."""
    if isinstance(text, bool):
        raise ValueError(error_msg)
    if isinstance(text, int):
        value = text
    elif isinstance(text, str):
        raw = text.strip()
        if not raw or not raw.isascii():
            raise ValueError(error_msg)
        if raw[0] in "+-":
            if not raw[1:].isdigit():
                raise ValueError(error_msg)
        elif not raw.isdigit():
            raise ValueError(error_msg)
        value = int(raw)
    else:
        raise ValueError(error_msg)

    if value < min_val or value > max_val:
        raise ValueError(error_msg)
    return value


def check_price(text):
    """Giá là số nguyên từ 1000 đến 5000000; sai thì ValueError."""
    return _parse_int_in_range(text, 1000, 5000000, "Giá phải là số nguyên từ 1000 đến 5000000")


def find_index(items, name):
    """Vị trí sản phẩm có tên name (không phân biệt hoa thường, bỏ khoảng trắng hai đầu); không có thì -1."""
    if not isinstance(name, str):
        return -1
    target = name.strip().lower()
    for idx, (item_name, _) in enumerate(items):
        if item_name.strip().lower() == target:
            return idx
    return -1


def add_item(items, name, price_text):
    """Thêm sản phẩm vào cuối; trả tên đã bỏ khoảng trắng."""
    clean_name = name.strip() if isinstance(name, str) else ""
    if not clean_name:
        raise ValueError("Tên sản phẩm không được để trống")
    if find_index(items, clean_name) != -1:
        raise ValueError(f"Sản phẩm đã có: {clean_name}")
    price = check_price(price_text)
    items.append((clean_name, price))
    return clean_name


def update_price(items, name, price_text):
    """Đổi giá sản phẩm đã có; trả (tên, giá cũ, giá mới)."""
    clean_name = name.strip() if isinstance(name, str) else ""
    idx = find_index(items, clean_name)
    if idx == -1:
        raise ValueError(f"Không có sản phẩm {clean_name}")
    new_price = check_price(price_text)
    orig_name, old_price = items[idx]
    items[idx] = (orig_name, new_price)
    return (orig_name, old_price, new_price)


def comes_first(x, y):
    """True nếu x đứng trước hoặc ngang y: giá nhỏ hơn, cùng giá thì tên nhỏ hơn hoặc bằng."""
    return (x[1], x[0]) <= (y[1], y[0])


def merge_sort_items(items):
    """List MỚI xếp giá tăng dần, cùng giá theo tên; Merge sort tự viết (cắt tại len // 2); không sửa items."""
    if len(items) <= 1:
        return items[:]

    mid = len(items) // 2
    left = merge_sort_items(items[:mid])
    right = merge_sort_items(items[mid:])

    # Trộn hai nửa đã xếp bằng hai con trỏ i, j trong O(n)
    merged = []
    i = 0
    j = 0
    while i < len(left) and j < len(right):
        if comes_first(left[i], right[j]):
            merged.append(left[i])
            i += 1
        else:
            merged.append(right[j])
            j += 1
    merged.extend(left[i:])
    merged.extend(right[j:])
    return merged


def cheapest(items, k_text):
    """k sản phẩm rẻ nhất (k từ 1 đến số sản phẩm), theo thứ tự tăng dần."""
    total = len(items)
    k = _parse_int_in_range(k_text, 1, total, f"Số sản phẩm phải từ 1 đến {total}")
    return merge_sort_items(items)[:k]
