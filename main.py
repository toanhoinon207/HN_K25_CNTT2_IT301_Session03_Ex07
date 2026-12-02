from doi_soat import (
    make_books,
    format_money,
    total_amount,
    add_tx,
    reconcile_v1,
    reconcile_v2,
    benchmark
)


# Hiển thị menu chính
def show_menu():
    print("\n===== VNPAY - ĐỐI SOÁT CUỐI NGÀY =====")
    print("1. Xem tóm tắt hai sổ")
    print("2. Thêm giao dịch")
    print("3. Đối soát")
    print("4. Đo so sánh hai giải pháp")
    print("5. Thoát")


# Chức năng 1: Xem tóm tắt
def show_summary(system, bank):
    print(
        f"Hệ thống: {len(system)} giao dịch, "
        f"tổng {format_money(total_amount(system))}đ"
    )

    print(
        f"Ngân hàng: {len(bank)} giao dịch, "
        f"tổng {format_money(total_amount(bank))}đ"
    )


# Chức năng 2: Thêm giao dịch
def create_tx(system, bank):
    print("1. Hệ thống  2. Ngân hàng")

    choice = input("Chọn sổ: ").strip()

    if choice == "1":
        book = system
    elif choice == "2":
        book = bank
    else:
        print("Lựa chọn không hợp lệ.")
        return

    code = input("Mã giao dịch: ")
    amount = input("Số tiền: ")

    try:
        tx = add_tx(book, code, amount)

        print(
            f"Đã thêm {tx[0]} {format_money(tx[1])}đ. "
            f"Sổ có {len(book)} giao dịch."
        )

    except ValueError as error:
        print(f"Lỗi: {error}")


# Hiển thị nhóm giao dịch
def format_codes(codes):
    if len(codes) == 0:
        return "(không có)"

    return ", ".join(codes)


# Hiển thị nhóm lệch số tiền
def format_mismatches(mismatches):
    if len(mismatches) == 0:
        return "(không có)"

    results = []

    for tx in mismatches:
        code, system_amount, bank_amount = tx

        results.append(
            f"{code} hệ thống "
            f"{format_money(system_amount)}đ, "
            f"ngân hàng {format_money(bank_amount)}đ"
        )

    return "; ".join(results)


# Chức năng 3: Đối soát
def show_reconciliation(system, bank):
    print("1. Giải pháp 1  2. Giải pháp 2")

    choice = input("Chọn giải pháp: ").strip()

    if choice == "1":
        result = reconcile_v1(system, bank)

    elif choice == "2":
        result = reconcile_v2(system, bank)

    else:
        print("Lựa chọn không hợp lệ.")
        return

    only_system, only_bank, mismatches = result

    print(
        f"Chỉ có ở hệ thống: "
        f"{format_codes(only_system)}"
    )

    print(
        f"Chỉ có ở ngân hàng: "
        f"{format_codes(only_bank)}"
    )

    print(
        f"Lệch số tiền: "
        f"{format_mismatches(mismatches)}"
    )


# Chức năng 4: Benchmark
def show_benchmark():
    results = benchmark()

    print("n | giải pháp 1 (ms) | giải pháp 2 (ms)")

    previous_old = None
    previous_new = None

    for n, old_ms, new_ms in results:
        if previous_old is None:
            print(f"{n} | {old_ms:.1f} | {new_ms:.1f}")

        else:
            old_ratio = old_ms / previous_old
            new_ratio = new_ms / previous_new

            print(
                f"{n} | "
                f"{old_ms:.1f} (x{old_ratio:.1f}) | "
                f"{new_ms:.1f} (x{new_ratio:.1f})"
            )

        previous_old = old_ms
        previous_new = new_ms


# Chương trình chính
def main():
    system, bank = make_books()

    while True:
        show_menu()

        choice = input(
            "Chọn chức năng (1-5): "
        ).strip()

        if choice == "1":
            show_summary(system, bank)

        elif choice == "2":
            create_tx(system, bank)

        elif choice == "3":
            show_reconciliation(system, bank)

        elif choice == "4":
            show_benchmark()

        elif choice == "5":
            print("Đã lưu biên bản đối soát. Tạm biệt!")
            break

        else:
            print(
                "Lựa chọn không hợp lệ, "
                "vui lòng nhập số từ 1 đến 5."
            )


if __name__ == "__main__":
    main()