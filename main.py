
"""Chương trình menu dòng lệnh cho kho sách Fahasa."""

from kho_sach import ( make_books, money, format_book, stock_summary, find_book, add_stock, add_book, sell_book, top_stock )


def show_menu():
    """In menu chính."""

    print()
    print("===== FAHASA NGUYỄN HUỆ - QUẢN LÝ KHO SÁCH =====")
    print("1. Xem kho sách")
    print("2. Nhập sách")
    print("3. Bán sách")
    print("4. Top 3 sách tồn nhiều nhất")
    print("5. Thoát")


def show_books(books):
    """Chức năng 1: Xem kho sách."""

    if not books:
        print("Kho sách đang trống.")
        return

    for i, book in enumerate(books, 1):
        print(f"{i}. {format_book(book)}")

    total_books, total_qty, total_value = stock_summary(books)

    print("----------------------------------------")
    print(f"Tổng số đầu sách: {total_books}")
    print(f"Tổng số cuốn tồn: {total_qty}")
    print(f"Tổng giá trị tồn: {money(total_value)}")


def receive_menu(books):
    """Chức năng 2: Nhập sách."""

    code = input("Nhập mã sách: ")

    book = find_book(books, code)

    try:
        if book is not None:
            qty = input("Nhập số lượng cần nhập thêm: ")

            new_qty = add_stock(book, qty)

            print("Nhập sách thành công!")
            print(f"Số lượng tồn mới: {new_qty} cuốn")

        else:
            title = input("Nhập tên sách: ")
            price = input("Nhập giá bán: ")
            qty = input("Nhập số lượng: ")

            new_book = add_book(
                books, code, title, price, qty
            )

            print("Thêm sách mới thành công!")
            print(format_book(new_book))

    except ValueError as e:
        print(f"Lỗi: {e}")


def sell_menu(books):
    """Chức năng 3: Bán sách."""

    code = input("Nhập mã sách cần bán: ")
    qty = input("Nhập số lượng cần bán: ")

    try:
        book = sell_book(books, code, qty)

        print("Bán sách thành công!")
        print(format_book(book))

    except ValueError as e:
        print(f"Lỗi: {e}")


def top_menu(books):
    """Chức năng 4: Top 3 sách tồn nhiều nhất."""

    if not books:
        print("Kho sách đang trống.")
        return

    result = top_stock(books, 3)

    print("Top 3 sách tồn nhiều nhất:")

    for i, book in enumerate(result, 1):
        print(f"{i}. {format_book(book)}")


def main():
    """Vòng lặp menu chính."""

    books = make_books()

    while True:
        show_menu()

        choice = input("Chọn chức năng (1-5): ").strip()

        match choice:
            case "1":
                show_books(books)

            case "2":
                receive_menu(books)

            case "3":
                sell_menu(books)

            case "4":
                top_menu(books)

            case "5":
                print("Thoát chương trình.")
                break

            case _:
                print("Lựa chọn không hợp lệ. Vui lòng chọn từ 1 đến 5.")


if __name__ == "__main__":
    main()
