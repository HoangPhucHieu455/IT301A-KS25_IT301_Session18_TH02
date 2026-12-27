# Phân tích và thiết kế: bảng giá khuyến mãi Co.opmart

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| **1. Xem bảng giá (thấp đến cao)** | Chọn `"1"` (`str`) | In từng dòng `<i>. <Tên> - <giá> đ` xếp theo giá tăng dần, cùng giá theo tên A–Z; bảng `items` gốc giữ nguyên thứ tự ngành hàng | - **Bẫy 1 (cùng giá):** `Bánh quy` đứng trước `Nước mắm 500ml` (cùng `39000`).<br>- **Bẫy 3 & 4:** List 1 phần tử trả bản sao mới; `items` gốc không đổi. |
| **2. Thêm sản phẩm** | `Tên sản phẩm` (`str`), `Giá (đồng)` (`str` số nguyên `1000..5000000`) | Thêm `(tên_sạch, giá)` vào cuối `items`, in `Đã thêm <tên>` | - Tên rỗng/toàn khoảng trắng: `Lỗi: Tên sản phẩm không được để trống`.<br>- Trùng tên (không phân biệt hoa thường): `Lỗi: Sản phẩm đã có: <tên>`.<br>- **Bẫy 2 (giá sai `<1000`, `>5000000`, âm, thập phân, chữ, rỗng):** `Lỗi: Giá phải là số nguyên từ 1000 đến 5000000`, không đổi `items`. |
| **3. Đổi giá** | `Tên sản phẩm` (`str`), `Giá mới (đồng)` (`str`) | Cập nhật giá mới cho sản phẩm trong `items`, in `Đã đổi giá <tên>: <cũ> -> <mới>` | - Không tìm thấy tên: `Lỗi: Không có sản phẩm <tên>`.<br>- Giá mới sai: `Lỗi: Giá phải là số nguyên từ 1000 đến 5000000`, giữ nguyên giá cũ. |
| **4. Xem k sản phẩm rẻ nhất** | `Số sản phẩm muốn xem` (`str` số nguyên `1..len(items)`) | In `k` sản phẩm rẻ nhất theo `merge_sort_items(items)[:k]` | - `k` ngoài `1..n`, `0`, âm, chữ, rỗng: `Lỗi: Số sản phẩm phải từ 1 đến <n>`. |
| **5. Thoát** | Chọn `"5"` (`str`) | In `Đang có <n> sản phẩm. Tạm biệt!` và dừng | - Chọn menu ngoài `1..5`: `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.` |

## 2. Luồng chương trình

1. **Khởi tạo:** Gọi `items = make_items()` (6 sản phẩm mẫu theo thứ tự ngành hàng).
2. **Vòng lặp menu (`while True`):**
   - Gọi `show_menu()`, đọc `choice = input("Chọn chức năng (1-5): ").strip()`.
   - **Chọn `"1"`:** Gọi `merge_sort_items(items)` tạo list mới đã sắp xếp và hiển thị bằng `show_rows(...)`.
   - **Chọn `"2"`:** Đọc tên và giá → gọi `add_item(items, name, price_text)` (chuẩn hóa tên, kiểm tra rỗng/trùng, kiểm tra giá nguyên `[1000, 5000000]`) → in `Đã thêm ...` hoặc bắt `ValueError` in `Lỗi: ...`.
   - **Chọn `"3"`:** Đọc tên và giá mới → gọi `update_price(items, name, price_text)` → in `Đã đổi giá ...` hoặc `Lỗi: ...`.
   - **Chọn `"4"`:** Đọc `k_text` → gọi `cheapest(items, k_text)` → in `show_rows(...)` hoặc `Lỗi: ...`.
   - **Chọn `"5"`:** In `Đang có <n> sản phẩm. Tạm biệt!` và thoát.

## 3. Merge sort: giải thuật, lưu đồ, cây chia trên 6 sản phẩm

**Các bước thuật toán `merge_sort_items(items)`:**
- **B1 (Cơ sở):** Nếu `len(items) <= 1`, trả về bản sao `items[:]` (đảm bảo trả về list mới kể cả khi chỉ có 1 phần tử).
- **B2 (Chia):** Tính `mid = len(items) // 2`, tách `items[:mid]` và `items[mid:]`.
- **B3 (Xếp nửa trái):** Gọi đệ quy `left = merge_sort_items(items[:mid])`.
- **B4 (Xếp nửa phải):** Gọi đệ quy `right = merge_sort_items(items[mid:])`.
- **B5 (Trộn):** Dùng hai chỉ số `i = 0, j = 0`; so sánh bằng `comes_first(left[i], right[j])` (`(giá, tên)` nhỏ hơn hoặc bằng) để đưa phần tử nhỏ hơn vào `merged`, rồi nối phần còn dư của `left[i:]` và `right[j:]`.

```mermaid
flowchart TD
    S["merge_sort_items(items)"] --> B1{"len(items) <= 1?"}
    B1 -- "Có" --> R1["Trả bản sao items[:]"]
    B1 -- "Không" --> B2["mid = len(items) // 2"]
    B2 --> B3["left = merge_sort_items(items[:mid])"]
    B3 --> B4["right = merge_sort_items(items[mid:])"]
    B4 --> B5["Trộn left và right theo comes_first"]
    B5 --> R2["Trả list merged mới"]
```

**Cây chia và các lần trộn trên 6 sản phẩm mẫu** *(viết gọn `(Tên, Giá)`)*:
`[("Sữa",32k), ("Gạo",165k), ("Nước mắm",39k), ("Dầu ăn",52k), ("Mì",105k), ("Bánh quy",39k)]` (`mid = 3`):

```text
Chia:
  [Sữa(32k), Gạo(165k), Nước mắm(39k)]            |        [Dầu ăn(52k), Mì(105k), Bánh quy(39k)]
    /                    \                        |          /                      \
[Sữa(32k)]     [Gạo(165k), Nước mắm(39k)]         |    [Dầu ăn(52k)]      [Mì(105k), Bánh quy(39k)]
                   /            \                 |                            /            \
             [Gạo(165k)]  [Nước mắm(39k)]         |                      [Mì(105k)]    [Bánh quy(39k)]

Trộn:
1. [Gạo(165k)] + [Nước mắm(39k)] -> [Nước mắm(39k), Gạo(165k)]
2. [Sữa(32k)] + [Nước mắm(39k), Gạo(165k)] -> [Sữa(32k), Nước mắm(39k), Gạo(165k)]
3. [Mì(105k)] + [Bánh quy(39k)] -> [Bánh quy(39k), Mì(105k)]
4. [Dầu ăn(52k)] + [Bánh quy(39k), Mì(105k)] -> [Bánh quy(39k), Dầu ăn(52k), Mì(105k)]
5. Trộn cuối cùng:
   - So 32k <= 39k -> Sữa(32k)
   - So Nước mắm(39k) với Bánh quy(39k): cùng giá, "Bánh quy" < "Nước mắm" -> Bánh quy(39k)
   - So Nước mắm(39k) <= Dầu ăn(52k) -> Nước mắm(39k)
   - So Gạo(165k) với Dầu ăn(52k) -> Dầu ăn(52k)
   - So Gạo(165k) với Mì(105k) -> Mì(105k)
   - Còn dư left -> Gạo(165k)
   => [Sữa(32k), Bánh quy(39k), Nước mắm(39k), Dầu ăn(52k), Mì(105k), Gạo(165k)]
```

## 4. Ba câu hỏi kiểm tra đệ quy

1. **Điều kiện dừng đúng chưa?** Đúng (`len(items) <= 1` trả `items[:]`), chặn được cả list rỗng `[]` và list 1 phần tử.
2. **Bài toán con có nhỏ đi và tiến về điều kiện dừng không?** Có: với mọi `len(items) >= 2`, `mid = len(items) // 2` thỏa `1 <= mid < len(items)`, nên cả `items[:mid]` và `items[mid:]` đều ngắn hơn hẳn `items` ban đầu và chắc chắn giảm về `len <= 1`.
3. **Bước kết hợp (trộn) có ghép đúng kết quả hai nửa đã xếp không?** Có: vòng `while` dùng `comes_first(left[i], right[j])` đưa từng phần tử nhỏ hơn vào `merged` và nối phần còn lại, tạo ra list hoàn chỉnh đúng thứ tự `(giá, tên)`.
- **Điều gì xảy ra nếu cơ sở chỉ viết `if len(items) == 1:`:** Khi truyền vào **list rỗng `[]`** (`len = 0`), điều kiện `len == 1` là `False`, `mid = 0 // 2 = 0`, hàm gọi đệ quy vô tận `merge_sort_items([])` trên chính list rỗng và bị sập **`RecursionError: maximum recursion depth exceeded`**.

## 5. Big-O và so sánh với Selection sort

- **Độ phức tạp của `merge_sort_items` (với `n` sản phẩm):**
  - **Thời gian:** **`O(n log n)`** trong mọi trường hợp (tốt nhất, trung bình, xấu nhất), vì cây chia có chiều cao $\lceil \log_2 n \rceil$ tầng và mỗi tầng trộn tốn `O(n)`.
  - **Bộ nhớ phụ:** **`O(n)`** (tạo các lát cắt `items[:mid]`, `items[mid:]` và list `merged` mới ở mỗi bước trộn).
- **Vì sao `50.000` sản phẩm Merge sort chạy xong nhanh còn Selection sort thì không:**
  - Merge sort (`O(n log n)`) với `n = 50.000` chỉ thực hiện khoảng $50.000 \times \log_2(50.000) \approx \mathbf{780.000}$ phép so sánh → chạy xong trong chưa tới **1 giây** (đạt ngưỡng `< 3` giây).
  - Selection sort (`O(n²)`) phải thực hiện $\frac{50.000 \times 49.999}{2} \approx \mathbf{1,25 \times 10^9}$ phép so sánh (gấp hơn **1.600 lần**), mất hàng chục giây đến hàng phút trên Python.
