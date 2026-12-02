1. Phân tích Input/Output
Chức năng 1: Xem danh sách đơn và tổng tiền thu hộ
- Input: Danh sách đơn hàng.
- Output: Hiển thị thông tin từng đơn, số thứ tự và tổng tiền thu hộ.
- Trường hợp danh sách có 5 đơn: Hiển thị 5 đơn và tổng tiền là 2.149.000đ.
- Trường hợp danh sách rỗng: Hiển thị 0 đơn, thu hộ 0đ.

Chức năng 2: Thêm đơn mới
- Input: Mã đơn, người nhận, quận, tiền thu hộ.
- Output: Thêm đơn vào cuối danh sách và thông báo thành công.
- Mã đơn được chuyển thành chữ in hoa và loại bỏ khoảng trắng hai đầu.
- Nếu mã đơn trống, mã bị trùng, người nhận trống, quận trống hoặc tiền thu hộ không hợp lệ thì báo lỗi và không thêm đơn.

Chức năng 3: Tra cứu đơn theo mã
- Input: Mã đơn cần tìm.
- Output: Hiển thị thông tin đơn hàng nếu tìm thấy.
- Nếu không tìm thấy, thông báo không tìm thấy đơn.
- Mã tra cứu không phân biệt chữ hoa và chữ thường.
- Hiển thị số lần so sánh mã trong quá trình tìm kiếm.

Chức năng 4: Đếm đơn theo quận
- Input: Tên quận cần tìm.
- Output: Hiển thị số đơn thuộc quận đó.
- Không phân biệt chữ hoa và chữ thường.

Chức năng 5: Thoát chương trình
- Input: Người dùng chọn số 5.
- Output: In thông báo "Đã lưu ca làm việc. Tạm biệt!" và kết thúc chương trình.


2. Luồng chương trình:

1. Khởi tạo danh sách đơn hàng mẫu.
2. Hiển thị menu gồm 5 chức năng.
3. Nhận lựa chọn của người dùng.
4. Nếu chọn 1: Hiển thị danh sách và tổng tiền.
5. Nếu chọn 2: Nhập thông tin và thêm đơn mới.
6. Nếu chọn 3: Nhập mã và tìm kiếm đơn.
7. Nếu chọn 4: Nhập quận và đếm số đơn.
8. Nếu chọn 5: In thông báo và thoát.
9. Nếu nhập sai: Thông báo lỗi và hiển thị lại menu.
10. Tiếp tục lặp cho đến khi người dùng chọn 5.


3. Bảng số lần so sánh tra cứu
Danh sách có 5 đơn:
| Trường hợp | Mã cần tìm | Số lần so sánh |
|---|---|---:|
| Ở đầu danh sách | GH1001 | 1 |
| Ở cuối danh sách | GH1005 | 5 |
| Không tồn tại | GH9999 | 5 |

Với n đơn hàng:
- Tốt nhất: 1 lần so sánh.
- Xấu nhất: n lần so sánh.



4. Big-O thời gian
| Chức năng | Độ phức tạp | Lý do |
|---|---|---|
| Xem danh sách và tổng tiền | O(n) | Duyệt qua toàn bộ danh sách |
| Thêm đơn mới | O(n) | Kiểm tra mã trùng bằng cách duyệt danh sách |
| Tìm kiếm đơn | O(n) | Có thể phải duyệt toàn bộ danh sách |
| Đếm đơn theo quận | O(n) | Duyệt qua toàn bộ danh sách |




















