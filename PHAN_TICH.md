# Phân tích và thiết kế: tổng đài Mobifone

## 1. Input / Output

| Chức năng | Input | Output | Trường hợp lỗi |
|---|---|---|---|
| Xem hàng chờ | Không | Danh sách, số cuộc gọi | Hàng rỗng |
| Cuộc gọi đến | SĐT (str) | Mã, SĐT, vị trí | Số sai, số trùng |
| Nhận cuộc gọi | Không | Cuộc gọi đầu hàng | Hàng rỗng |
| Xem tiếp theo | Không | Cuộc gọi đầu hàng | Hàng rỗng |
| Thoát | Không | Kết thúc | Không |
| Menu | Lựa chọn (str) | Thực hiện chức năng | Menu sai |

## 2. Luồng chương trình

Khởi tạo hàng chờ
Hiển thị menu
Nhập lựa chọn
Thực hiện chức năng
In kết quả hoặc lỗi
Quay lại menu (chọn 5 thì thoát)

## 3. Sơ đồ head, tail

Ban đầu:
CG001 -> CG002 -> CG003
head = CG001, tail = CG003

Nhận CG001:
CG002 -> CG003
head = CG002, tail = CG003

Nhận CG002:
CG003
head = tail = CG003

Nhận CG003:
Rỗng
head = tail = None

Thêm CG004:
CG004
head = tail = CG004
## 4. Big-O và so với list

| Phương thức | Big-O |
|---|---|
| enqueue() | O(1) |
| dequeue() | O(1) |
| peek() | O(1) |
| is_empty() | O(1) |
| size() | O(1) |
| incoming() | O(n) |
| answer() | O(1) |
| waiting() | O(n) |

- head: lấy phần tử đầu.
- tail: thêm phần tử cuối.
- Hàng rỗng: head = tail = None.
- incoming() duyệt để kiểm tra số trùng.
- list.pop(0) mất O(n) do phải dịch phần tử.
- LinkedQueue thêm và lấy trong O(1), phù hợp FIFO.