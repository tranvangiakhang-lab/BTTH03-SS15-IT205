available_seats = 50
flight_revenue = 0.0

BASE_PRICE = 2000.0
MAX_SEATS = 50


def calculate_ticket_cost(ticket_count, ticket_class):
    """
    Calculate total ticket payment.

    Args:
        ticket_count (int): Number of tickets.
        ticket_class (int): 1 = Economy, 2 = Business.

    Returns:
        float: Total payment including 5% service fee.
    """

    if ticket_class == 1:
        ticket_price = BASE_PRICE
    else:
        ticket_price = BASE_PRICE * 1.5

    subtotal = ticket_price * ticket_count
    service_fee = subtotal * 0.05

    total_payment = subtotal + service_fee

    return total_payment


def book_tickets(ticket_count, total_payment):
    """
    Process ticket booking and update flight data.

    Args:
        ticket_count (int): Number of tickets.
        total_payment (float): Total payment.

    Returns:
        bool: Booking status.
    """

    global available_seats
    global flight_revenue

    if ticket_count > available_seats:
        return False

    available_seats -= ticket_count
    flight_revenue += total_payment

    return True


def cancel_tickets(ticket_count):
    """
    Cancel tickets and process refund.

    Args:
        ticket_count (int): Number of tickets to cancel.

    Returns:
        float | None:
            Refund amount if successful.
            None if cancellation is invalid.
    """

    global available_seats
    global flight_revenue

    if available_seats + ticket_count > MAX_SEATS:
        return None

    refund_amount = ticket_count * BASE_PRICE * 0.8

    available_seats += ticket_count
    flight_revenue -= refund_amount

    return refund_amount


def display_flight_status():
    """
    Display flight report.

    Report includes:
    - Maximum capacity
    - Booked seats
    - Available seats
    - Current flight revenue

    Returns:
        None
    """

    booked_seats = MAX_SEATS - available_seats

    print("\n--- TÌNH TRẠNG CHUYẾN BAY VN2026 ---")
    print(f"Sức chứa tối đa: {MAX_SEATS}")
    print(f"Ghế đã đặt: {booked_seats}")
    print(f"Ghế trống: {available_seats}")
    print(f"Tổng doanh thu hiện tại: ${flight_revenue:.1f}")


def get_ticket_class_name(ticket_class):
    """
    Return class name.

    Args:
        ticket_class (int)

    Returns:
        str
    """

    if ticket_class == 1:
        return "Economy"

    return "Business"


def main():
    while True:
        print("\n============= SKYBOOKING SYSTEM =============")
        print("Chuyến bay: VN2026 | Khởi hành: Hà Nội")
        print("1. Đặt vé máy bay")
        print("2. Hủy vé & Hoàn tiền")
        print("3. Xem tình trạng chuyến bay")
        print("4. Đóng hệ thống")
        print("=============================================")

        choice = input("Chọn chức năng (1-4): ")

        if choice == "1":
            print("\n--- ĐẶT VÉ MÁY BAY ---")

            while True:
                try:
                    ticket_count = int(
                        input("Nhập số lượng vé: ")
                    )

                    if ticket_count > 0:
                        break

                    print("Số lượng vé không hợp lệ.")

                except ValueError:
                    print("Số lượng vé không hợp lệ.")

            while True:
                try:
                    ticket_class = int(
                        input(
                            "Chọn hạng vé (1: Economy, 2: Business): "
                        )
                    )

                    if ticket_class in (1, 2):
                        break

                    print("Hạng vé không hợp lệ.")

                except ValueError:
                    print("Hạng vé không hợp lệ.")

            if ticket_count > available_seats:
                print(
                    f"Rất tiếc, chuyến bay chỉ còn "
                    f"{available_seats} chỗ trống."
                )
                continue

            total_payment = calculate_ticket_cost(
                ticket_count,
                ticket_class
            )

            if ticket_class == 1:
                ticket_price = BASE_PRICE
            else:
                ticket_price = BASE_PRICE * 1.5

            subtotal = ticket_price * ticket_count
            service_fee = subtotal * 0.05

            print("-> Xác nhận đặt chỗ:")
            print(
                f"Số lượng: {ticket_count} | "
                f"Hạng: {get_ticket_class_name(ticket_class)}"
            )
            print(f"Tạm tính: ${subtotal}")
            print(f"Phí dịch vụ (5%): ${service_fee}")
            print(f"Tổng thanh toán: ${total_payment}")

            success = book_tickets(
                ticket_count,
                total_payment
            )

            if success:
                print(
                    f"Đặt vé thành công! "
                    f"Ghế trống còn lại: {available_seats}"
                )

        elif choice == "2":
            print("\n--- HỦY VÉ & HOÀN TIỀN ---")

            while True:
                try:
                    ticket_count = int(
                        input(
                            "Nhập số lượng vé muốn hủy: "
                        )
                    )

                    if ticket_count > 0:
                        break

                    print("Số lượng vé không hợp lệ.")

                except ValueError:
                    print("Số lượng vé không hợp lệ.")

            refund_amount = cancel_tickets(
                ticket_count
            )

            if refund_amount is None:
                print(
                    "Lỗi: Số lượng vé hủy vượt quá "
                    "số vé đã bán ra."
                )
            else:
                print(
                    f"Hủy vé thành công. "
                    f"Hệ thống đã hoàn lại: "
                    f"${refund_amount} "
                    f"(80% giá cơ bản)."
                )
                print(
                    f"Ghế trống hiện tại: "
                    f"{available_seats}"
                )

        elif choice == "3":
            display_flight_status()

        elif choice == "4":
            print(
                "Đóng hệ thống thành công. "
                "Tạm biệt!"
            )
            break

        else:
            print("Lựa chọn không hợp lệ.")


main()