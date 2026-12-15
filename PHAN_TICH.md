# Phân tích và thiết kế: lịch sử xem Galaxy Play

## 1. Input / Output

| Chức năng          | Dữ liệu nhập (kiểu)          | Kết quả in ra khi hợp lệ                                                            | Thông báo trong các bẫy                                                                                                             |
| ------------------ | ---------------------------- | ----------------------------------------------------------------------------------- | ----------------------------------------------------------------------------------------------------------------------------------- |
| 1. Xem lịch sử     | Thứ tự `1` hoặc `2` (`str`)  | Chuỗi lịch sử (`to_text_backward` / `to_text`) và `<n> mục` (rỗng: `None`, `0 mục`) | Menu phụ sai: `Lựa chọn không hợp lệ.`                                                                                              |
| 2. Xem một phim    | Tên phim (`str`, 1–40 ký tự) | `Đã ghi <tên> vào lịch sử.` (vượt 6 mục in thêm `Đã bỏ mục cũ nhất: <tên_cũ>.`)     | Tên rỗng hoặc >40 ký tự: `Lỗi: Tên phim phải có từ 1 đến 40 ký tự`                                                                  |
| 3. Xóa mục vừa xem | Không có                     | `Đã xóa <tên> khỏi lịch sử.` (1 node: `head = tail = None`, `size = 0`)             | Rỗng: `Lỗi: Lịch sử xem đang trống`                                                                                                 |
| 4. Nhập mục cũ     | Tên phim (`str`, 1–40 ký tự) | `Đã nhập <tên> vào đầu lịch sử.`                                                    | Tên sai (kiểm tra trước): `Lỗi: Tên phim phải có từ 1 đến 40 ký tự`<br>Đủ 6 mục: `Lỗi: Lịch sử đã đủ 6 mục, không nhập thêm mục cũ` |
| 5. Thoát           | Không có                     | `Hẹn gặp lại trên Galaxy Play!`                                                     | Menu chính ngoài `1`–`5`: `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.`                                                     |

## 2. Luồng chương trình

1. Khởi tạo `history = make_history()` (4 mục mẫu; `head` cũ nhất, `tail` mới nhất).
2. Lặp cho đến khi chọn `5`:
   - In menu chính, đọc lựa chọn `1`–`5`.
   - `1`: Đọc thứ tự (`1` mới nhất trước -> `to_text_backward()`, `2` cũ nhất trước -> `to_text()`), in chuỗi và `<size> mục`; nhập sai thì báo lỗi.
   - `2`: Đọc tên phim -> gọi `watch()` (thêm cuối, vượt 6 mục thì xóa đầu) -> in kết quả.
   - `3`: Gọi `undo_last()` (xóa cuối) -> in kết quả.
   - `4`: Đọc tên phim -> gọi `import_old()` (kiểm tra tên, chưa đủ 6 thì thêm đầu) -> in kết quả.
   - `5`: In lời chào và thoát vòng lặp.
   - Khác `1`–`5`: In `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.`
3. Mọi lỗi dữ liệu (`ValueError`) đều được bắt và in `Lỗi: <thông báo>`, chương trình không bị dừng.

## 3. Sơ đồ prev, next

### Khi có 3 node (`A <-> B <-> C`)

- **Trước:** `None <- [A](head) <-> [B] <-> [C](tail) -> None` (`size = 3`)
- **Sau `remove_first()`** (dịch `head = head.next`, đặt `head.prev = None`):
  `None <- [B](head) <-> [C](tail) -> None` (`size = 2`)
- **Sau `remove_last()`** (dịch `tail = tail.prev`, đặt `tail.next = None`):
  `None <- [A](head) <-> [B](tail) -> None` (`size = 2`)

### Khi có 1 node (`A`)

- **Trước:** `None <- [A](head, tail) -> None` (`size = 1`)
- **Sau `remove_first()` hoặc `remove_last()`** (vì `head is tail` nên đưa cả hai về `None`):
  `head = None`, `tail = None` (`size = 0`)

## 4. Danh sách đơn và danh sách đôi

| Thao tác          | Danh sách đơn (Big-O)                       | Danh sách đôi (Big-O) | Ghi chú                                                                        |
| ----------------- | ------------------------------------------- | --------------------- | ------------------------------------------------------------------------------ |
| `add_first`       | O(1)                                        | O(1)                  | Thêm trực tiếp trước `head`                                                    |
| `add_last`        | O(1) (có `tail`) / O(n) (không có `tail`)   | O(1)                  | Nối trực tiếp sau `tail`                                                       |
| `remove_first`    | O(1)                                        | O(1)                  | Dịch `head = head.next`                                                        |
| `remove_last`     | O(n)                                        | O(1)                  | Danh sách đơn phải duyệt tìm node trước `tail`; danh sách đôi dùng `tail.prev` |
| In mới nhất trước | O(n) thời gian + O(n) bộ nhớ phụ (phải đảo) | O(n)                  | Danh sách đôi duyệt thẳng từ `tail` theo `prev`, không cần đảo                 |

**Bộ nhớ thêm mỗi node:** Mỗi node danh sách đôi tốn thêm **1 con trỏ `prev`** (1 tham chiếu đối tượng, 8 byte trên máy 64-bit, tức O(1) mỗi node). Với giới hạn 6 mục, mức tăng này rất nhỏ so với lợi ích đạt O(1) ở cả hai đầu và duyệt ngược trực tiếp.
