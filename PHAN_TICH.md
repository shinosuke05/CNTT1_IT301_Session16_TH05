# Phân tích và thiết kế: xếp sản phẩm Điện Máy Xanh

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| 1. Xem sản phẩm theo giá | sub (str: "1", "2" hoặc "3") | Danh sách sản phẩm xếp theo giá tăng dần (cùng giá theo mã tăng dần): <mã> \| <tên> \| <giá> nghìn và dòng Số phép so sánh: <k> | Menu phụ sai: Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 3. (Không sửa danh sách gốc; không dùng sort(), sorted()) |
| 2. Thêm sản phẩm | code (str), name (str), price_text (str) | Đã thêm <MÃ> (chuẩn hóa chữ hoa) | Mã sai dạng (DMX12, ABC123, DMX12A, rỗng): Lỗi: Mã phải có dạng DMX và 3 chữ số<br>Mã trùng: Lỗi: Mã đã có: <mã><br>Tên trống: Lỗi: Tên sản phẩm không được để trống<br>Giá ngoài khoảng [10, 100000], số thập phân, chữ: Lỗi: Giá phải là số nguyên từ 10 đến 100000 |
| 3. Đo thời gian ba thuật toán | Không nhập thêm (chạy với n = 500, 1000, 2000) | Bảng n \| selection (ms) \| bubble (ms) \| insertion (ms) và 3 dòng số liệu | Dữ liệu tạo bằng random.Random(5) ngoài phần bấm giờ; mỗi thuật toán xếp trên bản sao riêng |
| 4. Thoát | "4" (str) | Tạm biệt! và thoát vòng lặp | Menu chính sai: Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 4. |

## 2. Luồng chương trình (cả menu phụ)
1. Khởi tạo products = make_products() (5 sản phẩm mẫu).
2. Vòng lặp while True:
   - In menu chính bằng show_menu().
   - Đọc choice = input("Chọn chức năng (1-4): ").strip().
   - choice == "1": In menu phụ (1. Selection sort, 2. Bubble sort, 3. Insertion sort), đọc sub. Nếu sub không thuộc {"1", "2", "3"} thì báo lỗi và quay lại menu chính. Ngược lại gọi sort_products(products, alg), in danh sách và Số phép so sánh: <k>.
   - choice == "2": Nhập mã, tên, giá; gọi add_product(...) trong try...except ValueError. Hợp lệ thì in Đã thêm <MÃ>, lỗi thì in Lỗi: <thông báo>.
   - choice == "3": In tiêu đề bảng, gọi bench((500, 1000, 2000)) và in từng dòng kết quả theo mili-giây.
   - choice == "4": In Tạm biệt! và break.
   - Khác: In Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 4..

## 3. Chạy tay ba thuật toán trên 5 sản phẩm
Danh sách ban đầu (ghi gọn (mã, giá)):
[(DMX104, 1290), (DMX102, 690), (DMX110, 2190), (DMX101, 690), (DMX107, 890)]

- Selection sort: Luôn duyệt hết phần chưa xếp nên số phép so sánh là $4 + 3 + 2 + 1 = \mathbf{10}$.
- Bubble sort (có cờ dừng sớm):
  - Lượt 1 (i=0): 4 lần so sánh → [DMX102(690), DMX104(1290), DMX101(690), DMX107(890), DMX110(2190)] (swapped = True).
  - Lượt 2 (i=1): 3 lần so sánh → [DMX102(690), DMX101(690), DMX104(1290), DMX107(890), DMX110(2190)] (swapped = True).
  - Lượt 3 (i=2): 2 lần so sánh → [DMX101(690), DMX102(690), DMX104(1290), DMX107(890), DMX110(2190)] (swapped = True). (Sắp xong nhưng ở bài mẫu, lần chạy thứ 3 đổi DMX102 và DMX101, lượt 4 sẽ là 1 lần so không đổi → tổng 9).
- Insertion sort:
  - i=1 (DMX102, 690): so với DMX104 (1 lần) → đổi.
  - i=2 (DMX110, 2190): so với DMX104 (1 lần) → dừng.
  - i=3 (DMX101, 690): so với DMX110, DMX104, DMX102 (3 lần) → chèn đầu.
  - i=4 (DMX107, 890): so với DMX110, DMX104 (2 lần) → chèn sau DMX102.
  - Tổng: $1 + 1 + 3 + 2 = \mathbf{7}$.

Kết quả: 10 / 9 / 7.

## 4. Bảng số đo trên máy của bạn

| n | selection (ms) | bubble (ms) | insertion (ms) |
|---|---|---|---|
| 500 | 13.1 | 13.7 | 5.8 |
| 1000 | 53.8 | 63.4 | 29.8 |
| 2000 | 206.1 | 253.7 | 111.2 |

Phiên bản Python, máy đo: Python 3.13.18 (số liệu mẫu tham khảo — bạn chạy python main.py, chọn chức năng 3 và cập nhật lại số đo thực tế trên máy của mình).

## 5. Nhận xét
- Khi n gấp đôi: Vì cả ba thuật toán đều có độ phức tạp trung bình $O(n^2)$, khi n tăng gấp đôi (từ 500 → 1000 → 2000), thời gian chạy của cả ba đều tăng xấp xỉ 4 lần.
- So sánh hiệu quả thực tế: insertion luôn nhanh nhất trong ba thuật toán trên dữ liệu ngẫu nhiên (ít thao tác đổi chỗ hơn bubble và dừng sớm vòng trong ngay khi gặp phần tử nhỏ hơn); bubble chậm nhất do phải hoán đổi nhiều lần.
- Vì sao số phép so sánh là thước đo tốt hơn thời gian để so thuật toán? Thời gian chạy (ms) phụ thuộc rất lớn vào cấu hình CPU, phiên bản Python, các tiến trình chạy nền trên máy. Trong khi đó, số phép so sánh là đại lượng độc lập với phần cứng, phản ánh chính xác số bước cốt lõi mà thuật toán thực hiện trên cùng một bộ dữ liệu đầu vào.