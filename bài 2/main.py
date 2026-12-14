"""Chương trình menu dòng lệnh hàng chờ tổng đài Mobifone. Chạy: python main.py"""
from tong_dai import make_queue, incoming, answer, waiting


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== MOBIFONE - TỔNG ĐÀI 9090 =====")
    print("1. Xem hàng chờ")
    print("2. Có cuộc gọi đến")
    print("3. Nhận cuộc gọi")
    print("4. Xem cuộc gọi tiếp theo")
    print("5. Thoát")


def main():
    """Vòng lặp menu: đọc lựa chọn 1-5; lỗi dữ liệu in "Lỗi: <thông báo>"."""
    call_queue = make_queue()

    while True:
        show_menu()
        choice = input("Chọn chức năng (1-5): ").strip()

        if choice == "1":
            # Hiển thị toàn bộ cuộc gọi đang chờ và tổng số lượng
            waiting_calls = waiting(call_queue)
            if not waiting_calls:
                print("Không có cuộc gọi đang chờ.")
            else:
                for position, (call_id, phone) in enumerate(waiting_calls, start=1):
                    print(f"{position}. {call_id} | {phone}")
            print(f"Đang chờ: {call_queue.size()} cuộc gọi")

        elif choice == "2":
            # Tiếp nhận cuộc gọi mới vào hàng chờ
            phone_input = input("Số điện thoại: ")
            try:
                call_id, phone = incoming(call_queue, phone_input)
                print(f"Đã xếp {call_id} ({phone}), vị trí {call_queue.size()}.")
            except ValueError as error:
                print(f"Lỗi: {error}")

        elif choice == "3":
            # Tổng đài viên nhận cuộc gọi ở đầu hàng
            try:
                call_id, phone = answer(call_queue)
                print(f"Đang nghe {call_id} ({phone}).")
            except ValueError as error:
                print(f"Lỗi: {error}")

        elif choice == "4":
            # Xem cuộc gọi kế tiếp ở đầu hàng mà không lấy ra
            if call_queue.is_empty():
                print("Không có cuộc gọi đang chờ.")
            else:
                call_id, phone = call_queue.peek()
                print(f"Tiếp theo: {call_id} ({phone})")

        elif choice == "5":
            # Kết thúc chương trình
            print("Tổng đài kết thúc ca trực. Tạm biệt!")
            break

        else:
            # Xử lý bẫy nhập lựa chọn menu không hợp lệ
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")


if __name__ == "__main__":
    main()