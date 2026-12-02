"""Chương trình menu dòng lệnh cho quầy check-in Vietjet Air. Chạy: python main.py"""
from check_in import (
    BAGGAGE_LIMIT,
    baggage_stats,
    check_in,
    find_early_stop,
    find_linear,
    first_k,
    format_passenger,
    last_k,
    make_passengers,
    normalize_code,
    parse_count,
)


def show_menu():
    """In menu chính."""
    print()
    print("===== VIETJET VJ123 - QUẦY CHECK-IN =====")
    print("1. Xem danh sách hành khách")
    print("2. Check-in hành khách")
    print("3. Tra cứu mã đặt chỗ")
    print("4. Thống kê hành lý")
    print("5. Thoát")


def show_passengers_menu(passengers):
    """Chức năng 1: xem toàn bộ, k người đầu hoặc k người cuối."""
    print("1. Toàn bộ  2. k người đầu  3. k người cuối")
    sub_choice = input("Chọn cách xem: ").strip()

    if sub_choice == "1":
        if not passengers:
            print("Danh sách hành khách đang trống.")
            return
        for index, passenger in enumerate(passengers, start=1):
            print(f"{index}. {format_passenger(passenger)}")
        print(f"Tổng: {len(passengers)} hành khách.")
    elif sub_choice in ("2", "3"):
        k_text = input("Số hành khách: ")
        try:
            k = parse_count(k_text)
        except ValueError as error:
            print(f"Lỗi: {error}")
            return

        if not passengers:
            print("Danh sách hành khách đang trống.")
            return

        selected = first_k(passengers, k) if sub_choice == "2" else last_k(passengers, k)
        for index, passenger in enumerate(selected, start=1):
            print(f"{index}. {format_passenger(passenger)}")
    else:
        print("Lựa chọn không hợp lệ.")


def check_in_menu(passengers):
    """Chức năng 2: check-in hành khách mới vào đúng thứ tự mã."""
    code_text = input("Mã đặt chỗ: ")
    name = input("Họ tên: ")
    kg_text = input("Hành lý ký gửi (kg): ")

    try:
        position = check_in(passengers, code_text, name, kg_text)
        clean_code = normalize_code(code_text)
    except ValueError as error:
        print(f"Lỗi: {error}")
        return

    print(f"Đã check-in {clean_code} ở vị trí {position}/{len(passengers)}.")


def find_menu(passengers):
    """Chức năng 3: tra cứu mã đặt chỗ theo tìm tuần tự hoặc tìm có dừng sớm."""
    print("1. Tìm tuần tự  2. Tìm có dừng sớm")
    sub_choice = input("Chọn cách tìm: ").strip()
    if sub_choice not in ("1", "2"):
        print("Lựa chọn không hợp lệ.")
        return

    code_text = input("Mã đặt chỗ: ")
    try:
        clean_code = normalize_code(code_text)
        if sub_choice == "1":
            passenger, comparisons = find_linear(passengers, clean_code)
            label = "Tìm tuần tự"
        else:
            passenger, comparisons = find_early_stop(passengers, clean_code)
            label = "Tìm có dừng sớm"
    except ValueError as error:
        print(f"Lỗi: {error}")
        return

    if passenger is not None:
        print(f"{label}: {format_passenger(passenger)} (so sánh {comparisons} mã).")
    else:
        print(f"{label}: không có {clean_code} (so sánh {comparisons} mã).")


def stats_menu(passengers):
    """Chức năng 4: thống kê tổng hành lý và số khách vượt 20 kg."""
    total_kg, overweight_count = baggage_stats(passengers)
    print(f"Tổng hành lý: {total_kg} kg, vượt {BAGGAGE_LIMIT} kg: {overweight_count} hành khách.")


def main():
    """Vòng lặp menu chính."""
    passengers = make_passengers()
    while True:
        show_menu()
        choice = input("Chọn chức năng (1-5): ").strip()

        if choice == "1":
            show_passengers_menu(passengers)
        elif choice == "2":
            check_in_menu(passengers)
        elif choice == "3":
            find_menu(passengers)
        elif choice == "4":
            stats_menu(passengers)
        elif choice == "5":
            print("Đóng quầy check-in. Chúc chuyến bay tốt đẹp!")
            break
        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")


if __name__ == "__main__":
    main()