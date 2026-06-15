"""
CLI Program for Highlands Mini POS.
"""
import logging

from pos_logic import (
    display_menu,
    add_to_order,
    view_order,
    checkout,
    ItemNotFoundError,
    InvalidQuantityError
)

current_order = []


def main():
    """Main menu loop."""

    while True:

        print("\n========== HIGHLANDS MINI POS ==========")
        print("1. Xem thực đơn")
        print("2. Thêm món vào giỏ")
        print("3. Xem giỏ hàng & Tính tổng tiền")
        print("4. Thanh toán & Xóa giỏ hàng")
        print("5. Thoát ca làm việc")
        print("========================================")

        choice = input(
            "Chọn chức năng (1-5): "
        ).strip()

        if choice == "1":
            display_menu()

        elif choice == "2":

            print("\n--- THÊM MÓN VÀO GIỎ ---")

            try:

                drink_code = input(
                    "Nhập mã đồ uống: "
                )

                quantity = int(
                    input(
                        "Nhập số lượng: "
                    )
                )

                drink_name = add_to_order(
                    current_order,
                    drink_code,
                    quantity
                )

                print(
                    f"Đã thêm {quantity} x "
                    f"{drink_name} vào giỏ hàng."
                )

            except ValueError:

                print(
                    "Vui lòng nhập số lượng "
                    "là một số nguyên!"
                )

                logging.error(
                    "ValueError - Invalid quantity input"
                )

            except ItemNotFoundError:

                print(
                    "Mã đồ uống không hợp lệ, "
                    "vui lòng kiểm tra lại thực đơn!"
                )

                logging.warning(
                    "ItemNotFoundError - Code: %s",
                    drink_code.strip().upper()
                )

            except InvalidQuantityError:

                print(
                    "Số lượng phải lớn hơn 0!"
                )

                logging.warning(
                    "InvalidQuantityError - Quantity: %s",
                    quantity
                )

        elif choice == "3":
            view_order(current_order)

        elif choice == "4":
            checkout(current_order)

        elif choice == "5":

            logging.info(
                "Cashier logged out. "
                "System shutdown."
            )

            print(
                "Đã thoát ca làm việc. "
                "Hẹn gặp lại!"
            )

            break

        else:
            print(
                "Vui lòng chọn từ 1 đến 5."
            )


if __name__ == "__main__":
    main()