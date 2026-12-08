# 1. Input / Output
Chức năng               |	Dữ liệu nhập (kiểu)	    |Kết quả in ra khi hợp lệ	Thông báo trong các bẫy
1 Xem kho sách		    |không cần nhập	|danh sách sách, số đầu sách, số cuốn, tổng giá trị tồn kho   | Kho sách trống
2 Nhập sách		        |mã sách, tên sách, giá bạn, số lượng	|thông báo thành công và thông tin sách mới   |mã, tên ,giá, số lượng để troogns, mã đã tồn tại, số lượng pk nguyên dương
3 bán sách		        |mã sách, số lượng bán| thông báo bán thành công   |mã sách không có, số lượng pk nguyên dương, không đủ sacsh
4 không cần nhập        | hiển thị 3 đầu sách tồn kho lớn nhất	|kho sách đang trống   |
Menu                    | lựa chọn 1-5  |thực hiện chức năng tương ứng |lựa chọn không hợp lệ 			
# 2. Luồng chương trình
    1. Khởi tạo danh sách kho sách bằng make_books().
    2. Hiển thị menu gồm 5 chức năng.
    3. Người dùng nhập lựa chọn.
    4. Sử dụng match-case để gọi chức năng tương ứng:
    - 1: Xem kho sách và thống kê tồn kho.
    - 2: Nhập thêm sách hoặc thêm đầu sách mới.
    - 3: Bán sách và cập nhật số lượng tồn.
    - 4: Sắp xếp và hiển thị Top 3 sách tồn nhiều nhất.
    - 5: Thoát chương trình.
    5. Nếu nhập sai, thông báo lỗi và quay lại menu.
# 3. Top 3 và thứ tự của kho; bộ nhớ phụ
    - Sử dụng sorted() kết hợp enumerate() và lambda để tìm 3 đầu sách có số lượng tồn lớn nhất.
    - Khi số lượng tồn bằng nhau, giữ thứ tự ban đầu trong kho.
    - Không làm thay đổi danh sách books ban đầu.
    - Bộ nhớ phụ: O(n) do tạo danh sách tạm khi sắp xếp bằng sorted().
# 4. Big-O
Gọi n là số đầu sách trong kho.

Chức năng	| Big-O thời gi | Lý do
show_books	|    O(n)	    |   Duyệt danh sách để hiển thị và tính tổng tồn kho.
receive_menu|	O(n)        |	Tìm mã sách bằng cách duyệt danh sách.
sell_menu	|   O(n)	    |   Tìm sách theo mã bằng tìm kiếm tuần tự.
top_menu	| O(n log n)	|   Sắp xếp toàn bộ danh sách sách theo số lượng tồn.