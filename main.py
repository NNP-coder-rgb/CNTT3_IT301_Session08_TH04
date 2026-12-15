"""Chương trình menu dòng lệnh lịch sử xem Galaxy Play. Chạy: python main.py"""
from lich_su_xem import make_history, watch, undo_last, import_old


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== GALAXY PLAY - LỊCH SỬ XEM =====")
    print("1. Xem lịch sử")
    print("2. Xem một phim")
    print("3. Xóa mục vừa xem")
    print("4. Nhập mục cũ từ thiết bị khác")
    print("5. Thoát")


def main():
    """Vòng lặp menu: đọc lựa chọn 1-5; lỗi dữ liệu in "Lỗi: <thông báo>"."""
    history = make_history()
    while True:
        show_menu()
        try:
            choice = input("Chọn chức năng (1-5): ").strip()
        except EOFError:
            break

        if choice == "1":
            # Menu phụ chọn thứ tự hiển thị lịch sử xem
            print("1. Mới nhất trước  2. Cũ nhất trước")
            order_choice = input("Chọn thứ tự: ").strip()
            if order_choice == "1":
                print(history.to_text_backward())
                print(f"{history.size} mục")
            elif order_choice == "2":
                print(history.to_text())
                print(f"{history.size} mục")
            else:
                print("Lựa chọn không hợp lệ.")
        elif choice == "2":
            # Ghi nhận phim vừa xem vào cuối lịch sử
            raw_title = input("Tên phim: ")
            try:
                title, dropped_title = watch(history, raw_title)
            except ValueError as error:
                print(f"Lỗi: {error}")
            else:
                print(f"Đã ghi {title} vào lịch sử.")
                if dropped_title is not None:
                    print(f"Đã bỏ mục cũ nhất: {dropped_title}.")
        elif choice == "3":
            # Xóa mục vừa xem gần nhất (ở cuối danh sách)
            try:
                removed_title = undo_last(history)
            except ValueError as error:
                print(f"Lỗi: {error}")
            else:
                print(f"Đã xóa {removed_title} khỏi lịch sử.")
        elif choice == "4":
            # Nhập mục cũ từ thiết bị khác vào đầu lịch sử
            raw_title = input("Tên phim: ")
            try:
                title = import_old(history, raw_title)
            except ValueError as error:
                print(f"Lỗi: {error}")
            else:
                print(f"Đã nhập {title} vào đầu lịch sử.")
        elif choice == "5":
            print("Hẹn gặp lại trên Galaxy Play!")
            break
        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")


if __name__ == "__main__":
    main()
