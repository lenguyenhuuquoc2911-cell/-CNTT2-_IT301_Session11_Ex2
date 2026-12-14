# Phân tích và thiết kế: tổng đài Mobifone

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| **1. Xem hàng chờ** | `choice = "1"` (`str`) | Liệt kê từng dòng `<stt>. <mã> \| <sđt>` và dòng tổng kết `Đang chờ: <n> cuộc gọi` | Hàng chờ rỗng: in `Không có cuộc gọi đang chờ.` và `Đang chờ: 0 cuộc gọi` |
| **2. Có cuộc gọi đến** | `choice = "2"` (`str`), `phone_text` (`str` — chuỗi số điện thoại, cho phép có khoảng trắng đầu/cuối) | Cấp mã `CGxxx` mới, xếp vào cuối hàng và in `Đã xếp <mã> (<sđt>), vị trí <vị_trí>.` | - Số thiếu/thừa chữ số, không bắt đầu bằng `0`, chứa ký tự không phải số hoặc chuỗi rỗng: `Lỗi: Số điện thoại phải gồm 10 chữ số, bắt đầu bằng 0`<br>- Số điện thoại đã có sẵn trong hàng chờ: `Lỗi: Số <số> đang trong hàng chờ`<br>- Số đã từng được nghe xong gọi lại: hợp lệ, cấp mã `CGxxx` tiếp theo không tái sử dụng mã cũ |
| **3. Nhận cuộc gọi** | `choice = "3"` (`str`) | Lấy cuộc gọi đầu hàng ra khỏi hàng chờ và in `Đang nghe <mã> (<sđt>).` | Hàng chờ đang trống: `Lỗi: Không có cuộc gọi đang chờ` (chương trình không dừng) |
| **4. Xem cuộc gọi tiếp theo** | `choice = "4"` (`str`) | Xem phần tử tại `head` mà không lấy ra, in `Tiếp theo: <mã> (<sđt>)` (bấm nhiều lần vẫn giữ nguyên cuộc gọi và số lượng chờ) | Hàng chờ đang trống: `Không có cuộc gọi đang chờ.` |
| **5. Thoát** | `choice = "5"` (`str`) | In `Tổng đài kết thúc ca trực. Tạm biệt!` và thoát vòng lặp kết thúc chương trình | — |
| **Chọn menu ngoài 1–5** | `choice` (`str`, ví dụ `"x"`, `"0"`, `""`, `"6"`) | — | In `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.` và quay lại menu chính |

## 2. Luồng chương trình

**Bước 1 — Khởi tạo:**
- Tạo `call_queue = make_queue()` gồm 3 cuộc gọi mẫu (`CG001`, `CG002`, `CG003`), với `head` trỏ tới `CG001`, `tail` trỏ tới `CG003`, `_size = 3`, `issued = 3`.

**Bước 2 — Vòng lặp điều khiển CLI (`while True`):**
1. Gọi `show_menu()` để hiển thị 5 chức năng của tổng đài 9090.
2. Đọc lựa chọn từ bàn phím `choice = input("Chọn chức năng (1-5): ").strip()`.
3. Phân nhánh xử lý theo `choice`:
   - **Nếu `choice == "1"`:** Gọi `waiting(call_queue)` lấy danh sách cuộc gọi từ `head` đến `tail`. Nếu danh sách rỗng thì in `"Không có cuộc gọi đang chờ."`, ngược lại duyệt in từng cuộc gọi theo thứ tự từ 1. Cuối cùng in `"Đang chờ: <size> cuộc gọi"`.
   - **Nếu `choice == "2"`:** Đọc `phone_input = input("Số điện thoại: ")`. Gọi `incoming(call_queue, phone_input)` trong khối `try...except ValueError`:
     - Hàm `incoming` cắt khoảng trắng hai đầu, kiểm tra điều kiện 10 chữ số bắt đầu bằng `0`, sau đó duyệt chuỗi nút từ `head` để đảm bảo số chưa nằm trong hàng chờ.
     - Nếu hợp lệ: tăng `issued += 1`, tạo tuple `(CGxxx, phone)`, gọi `enqueue` gắn vào `tail`, rồi in `"Đã xếp <mã> (<sđt>), vị trí <size>."`.
     - Nếu vi phạm: bắt `ValueError` và in `"Lỗi: <thông báo>"`.
   - **Nếu `choice == "3"`:** Gọi `answer(call_queue)` trong khối `try...except ValueError`:
     - Nếu hàng rỗng: bắt `ValueError` và in `"Lỗi: Không có cuộc gọi đang chờ"`.
     - Nếu có cuộc gọi: gọi `dequeue()` lấy nút ở `head` và in `"Đang nghe <mã> (<sđt>)."`.
   - **Nếu `choice == "4"`:** Kiểm tra `call_queue.is_empty()`. Nếu rỗng in `"Không có cuộc gọi đang chờ."`; ngược lại gọi `call_queue.peek()` (không làm thay đổi `head`, `tail`, `_size`) và in `"Tiếp theo: <mã> (<sđt>)"`.
   - **Nếu `choice == "5"`:** In `"Tổng đài kết thúc ca trực. Tạm biệt!"` và dùng `break` thoát khỏi vòng lặp.
   - **Trường hợp khác:** In `"Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5."` rồi tiếp tục vòng lặp.

## 3. Sơ đồ head, tail

Trạng thái con trỏ `head`, `tail` và `_size` khi nhận hết 3 cuộc gọi (`CG001`, `CG002`, `CG003`) rồi tiếp nhận cuộc gọi mới (`CG004`):

**1. Trạng thái ban đầu (3 cuộc gọi trong hàng, `_size = 3`):**

    head ──► [CG001] ──► [CG002] ──► [CG003] ──► None
                                        ▲
                                     tail ──┘

**2. Sau `answer(q)` lần 1 — nhận `CG001` (`_size = 2`):**

    head ──► [CG002] ──► [CG003] ──► None
                            ▲
                         tail ──┘

**3. Sau `answer(q)` lần 2 — nhận `CG002` (`_size = 1`):**

    head ──► [CG003] ──► None
                ▲
             tail ──┘

**4. Sau `answer(q)` lần 3 — nhận `CG003`, hàng vừa rỗng (`_size = 0`):**
- Khi `self.head = self.head.next` làm `self.head` trở thành `None`, hàm `dequeue()` đặt luôn `self.tail = None` để không giữ con trỏ treo tới nút `CG003` đã bị xóa:

    head ──► None
    tail ──► None

**5. Sau `incoming(q, "0866123123")` — thêm cuộc gọi mới `CG004` (`_size = 1`):**
- Vì `self.tail is None`, hàm `enqueue()` gán cả `self.head` và `self.tail` cùng trỏ vào nút mới `[CG004]`:

    head ──► [CG004] ──► None
                ▲
             tail ──┘

## 4. Big-O và so với list

**Vì sao hàng đợi cần cả `head` và `tail`?**
- Hàng đợi hoạt động theo nguyên tắc **FIFO (First In, First Out)**: cuộc gọi vào trước ở **cuối hàng** phải được phục vụ trước ở **đầu hàng**.
- Nhờ có `head`, thao tác lấy cuộc gọi (`dequeue`) và xem cuộc gọi kế tiếp (`peek`) truy cập trực tiếp nút đầu tiên mà không cần duyệt.
- Nhờ có `tail`, thao tác thêm cuộc gọi mới (`enqueue`) gắn trực tiếp nút mới vào sau nút cuối mà không phải đi từ `head` tới cuối danh sách.

**Độ phức tạp thời gian (Big-O) của các phương thức trong `LinkedQueue` (với $n$ là số cuộc gọi đang chờ):**
- `enqueue(value)`: **$O(1)$** — tạo một `Node` mới, nối `self.tail.next` và cập nhật `self.tail`, `_size`.
- `dequeue()`: **$O(1)$** — đọc `self.head.value`, dời `self.head = self.head.next` và cập nhật `tail`, `_size`.
- `peek()`: **$O(1)$** — đọc trực tiếp `self.head.value`.
- `is_empty()`: **$O(1)$** — so sánh thuộc tính `self._size == 0`.
- `size()`: **$O(1)$** — trả về trực tiếp thuộc tính `self._size` được cập nhật sẵn.
- *(Lưu ý nghiệp vụ)*: hàm `incoming(queue, phone_text)` tốn **$O(n)$** do phải kiểm tra trùng số điện thoại đang chờ; hàm `waiting(queue)` tốn **$O(n)$** để gom toàn bộ cuộc gọi phục vụ hiển thị danh sách.

**Vì sao `list.pop(0)` không phù hợp khi hàng chờ dài?**
- Trong Python, `list` được cài đặt dưới dạng **mảng động (dynamic array)** lưu các phần tử liên tiếp nhau trong bộ nhớ.
- Khi gọi `list.pop(0)` để lấy cuộc gọi đầu hàng, toàn bộ $n - 1$ phần tử còn lại phía sau đều phải dịch chuyển sang trái 1 vị trí để lấp chỗ trống tại chỉ số `0`, khiến thao tác này tốn **$O(n)$**.
- Vào giờ cao điểm khi hàng chờ tổng đài có hàng nghìn hoặc hàng chục nghìn cuộc gọi, mỗi lần tổng đài viên nhận cuộc gọi đều phải dịch chuyển toàn bộ mảng gây sụt giảm hiệu năng nghiêm trọng; trong khi `LinkedQueue.dequeue()` chỉ đổi liên kết con trỏ `head` trong **$O(1)$** bất kể hàng chờ dài bao nhiêu.