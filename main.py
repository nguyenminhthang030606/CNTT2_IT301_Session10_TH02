"""Chương trình menu dòng lệnh tổng đài Mobifone."""

from tong_dai import make_queue, incoming, answer, waiting


def show_menu():
    print()
    print("===== MOBIFONE - TỔNG ĐÀI 9090 =====")
    print("1. Xem hàng chờ")
    print("2. Có cuộc gọi đến")
    print("3. Nhận cuộc gọi")
    print("4. Xem cuộc gọi tiếp theo")
    print("5. Thoát")


def main():
    queue = make_queue()

    while True:
        show_menu()
        choice = input("Chọn chức năng (1-5): ").strip()

        try:
            if choice == "1":
                for i, call in enumerate(waiting(queue), 1):
                    code, phone = call
                    print(f"{i}. {code} | {phone}")

                print(f"Đang chờ: {queue.size()} cuộc gọi")

            elif choice == "2":
                phone = input("Số điện thoại: ")
                code, phone = incoming(queue, phone)

                print(f"Đã xếp {code} ({phone}), vị trí {queue.size()}.")

            elif choice == "3":
                code, phone = answer(queue)
                print(f"Đang nghe {code} ({phone}).")

            elif choice == "4":
                if queue.is_empty():
                    raise ValueError("Không có cuộc gọi đang chờ")

                code, phone = queue.peek()
                print(f"Tiếp theo: {code} ({phone})")

            elif choice == "5":
                print("Tạm biệt!")
                break

            else:
                print("Lỗi: Chọn chức năng từ 1 đến 5")

        except (ValueError, IndexError) as error:
            print(f"Lỗi: {error}")


if __name__ == "__main__":
    main()