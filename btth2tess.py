"""
Business logic for Highlands Mini POS.
"""

import logging

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

DRINK_MENU = {
    "P1": {"name": "Phin Sữa Đá", "price": 35000},
    "F1": {"name": "Freeze Trà Xanh", "price": 55000},
    "T1": {"name": "Trà Sen Vàng", "price": 45000}
}


class ItemNotFoundError(Exception):
    """Raised when drink code does not exist."""


class InvalidQuantityError(Exception):
    """Raised when quantity is less than or equal to zero."""


def display_menu():
    """Display available drinks."""

    print("\n--- THỰC ĐƠN HIGHLANDS COFFEE ---")

    for code, item in DRINK_MENU.items():
        print(
            f"[{code}] - {item['name']} - "
            f"{item['price']:,} VNĐ"
        )


def add_to_order(current_order, drink_code, quantity):
    """
    Add item to order.

    Args:
        current_order (list): Current order list.
        drink_code (str): Drink code.
        quantity (int): Quantity.

    Raises:
        ItemNotFoundError
        InvalidQuantityError
    """

    drink_code = drink_code.strip().upper()

    if drink_code not in DRINK_MENU:
        raise ItemNotFoundError

    if quantity <= 0:
        raise InvalidQuantityError

    current_order.append(
        {
            "code": drink_code,
            "quantity": quantity
        }
    )

    logging.info(
        "Added %s of %s to order",
        quantity,
        drink_code
    )

    return DRINK_MENU[drink_code]["name"]


def calculate_total(current_order):
    """
    Calculate total amount.

    Args:
        current_order (list)

    Returns:
        int
    """

    total = 0

    for item in current_order:
        code = item["code"]
        quantity = item["quantity"]

        total += (
            DRINK_MENU[code]["price"]
            * quantity
        )

    return total


def view_order(current_order):
    """Display current order."""

    if not current_order:
        print(
            "Giỏ hàng trống, vui lòng chọn món "
            "(Chức năng 2)."
        )
        return

    print("\n--- GIỎ HÀNG HIỆN TẠI ---")
    print(
        "Mã SP | Tên đồ uống          | "
        "Đơn giá  | Số lượng | Thành tiền"
    )
    print("-" * 64)

    total = 0

    for item in current_order:
        code = item["code"]
        quantity = item["quantity"]

        name = DRINK_MENU[code]["name"]
        price = DRINK_MENU[code]["price"]

        subtotal = price * quantity
        total += subtotal

        print(
            f"{code:<5} | "
            f"{name:<20} | "
            f"{price:>8,} | "
            f"{quantity:^8} | "
            f"{subtotal:>10,} VNĐ"
        )

    print("-" * 64)
    print(
        f"Tổng tiền cần thanh toán: "
        f"{total:,} VNĐ"
    )


def checkout(current_order):
    """Checkout current order."""

    if not current_order:
        print(
            "Giỏ hàng trống, vui lòng chọn món "
            "(Chức năng 2)."
        )
        return

    total = calculate_total(current_order)

    print("\n--- THANH TOÁN ---")
    print(
        f"Tổng tiền cần thanh toán: "
        f"{total:,} VNĐ"
    )

    confirm = input(
        f"Xác nhận thanh toán "
        f"{total:,} VNĐ? (y/n): "
    ).strip().lower()

    if confirm == "y":
        logging.info("Checkout successful")
        current_order.clear()

        print("Thanh toán thành công.")
        print("Giỏ hàng đã được làm trống.")

    elif confirm == "n":
        print(
            "Đã hủy thao tác thanh toán. "
            "Quay lại menu chính."
        )

    else:
        print(
            "Lựa chọn không hợp lệ. "
            "Thanh toán đã bị hủy."
        )