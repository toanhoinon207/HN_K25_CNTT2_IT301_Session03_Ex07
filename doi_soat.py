import random
import timeit


SAMPLE_SYSTEM = [
    ["VP1001", 1500000],
    ["VP1002", 1200000],
    ["VP1003", 89000],
    ["VP1005", 1000000],
    ["VP1006", 510000]
]

SAMPLE_BANK = [
    ["VP1006", 510000],
    ["VP1003", 98000],
    ["VP1001", 1500000],
    ["VP1004", 485000],
    ["VP1002", 1200000]
]


# Tạo bản sao hai sổ giao dịch
def make_books():
    system = []
    bank = []

    for tx in SAMPLE_SYSTEM:
        system.append(tx.copy())

    for tx in SAMPLE_BANK:
        bank.append(tx.copy())

    return system, bank


# Tạo dữ liệu lớn để kiểm tra hiệu năng
def make_big_books(n):
    rng = random.Random(42)

    system = []
    bank = []

    for i in range(n):
        code = f"VP{1000 + i}"
        amount = rng.randint(10000, 10000000)

        system.append([code, amount])
        bank.append([code, amount])

    # Số giao dịch chỉ có ở mỗi sổ
    missing_count = n // 50

    # Số giao dịch lệch số tiền
    mismatch_count = min(n - missing_count, n // 100 + 10)

    # Thay đổi mã giao dịch
    for i in range(missing_count):
        bank[i][0] = f"VP{1000 + n + i}"

    # Thay đổi số tiền, không trùng nhóm thiếu
    for i in range(
        missing_count,
        missing_count + mismatch_count
    ):
        bank[i][1] += 1000

    # Xáo trộn thứ tự hai sổ
    rng.shuffle(system)
    rng.shuffle(bank)

    return system, bank


# Định dạng tiền
def format_money(amount):
    return f"{amount:,}".replace(",", ".")


# Tính tổng tiền
def total_amount(book):
    total = 0

    for tx in book:
        total += tx[1]

    return total


# Tóm tắt một sổ giao dịch
def summary(book):
    return len(book), total_amount(book)


# Tìm kiếm tuần tự
def find_tx(book, code):
    for tx in book:
        if tx[0] == code:
            return tx

    return None


# Thêm giao dịch
def add_tx(book, code, amount):
    code = str(code).strip().upper()
    amount = str(amount).strip()

    # Kiểm tra định dạng mã
    if (
        not code.startswith("VP")
        or len(code) < 6
        or not code[2:].isascii()
        or not code[2:].isdigit()
    ):
        raise ValueError(
            "Mã giao dịch phải gồm VP và 4 chữ số trở lên"
        )

    # Kiểm tra mã trùng
    if find_tx(book, code) is not None:
        raise ValueError(f"Mã {code} đã có trong sổ")

    # Kiểm tra số tiền
    if not amount.isascii() or not amount.isdigit():
        raise ValueError("Số tiền phải là số nguyên dương")

    amount = int(amount)

    if amount <= 0:
        raise ValueError("Số tiền phải là số nguyên dương")

    # Thêm giao dịch vào sổ
    tx = [code, amount]
    book.append(tx)

    return tx


# Giải pháp 1: Tìm kiếm tuần tự - O(n²)
def reconcile_v1(system, bank):
    only_system = []
    only_bank = []
    mismatches = []

    # Tìm giao dịch chỉ có ở hệ thống
    # và giao dịch lệch số tiền
    for system_tx in system:
        bank_tx = find_tx(bank, system_tx[0])

        if bank_tx is None:
            only_system.append(system_tx[0])

        elif system_tx[1] != bank_tx[1]:
            mismatches.append((
                system_tx[0],
                system_tx[1],
                bank_tx[1]
            ))

    # Tìm giao dịch chỉ có ở ngân hàng
    for bank_tx in bank:
        system_tx = find_tx(system, bank_tx[0])

        if system_tx is None:
            only_bank.append(bank_tx[0])

    # Sắp xếp kết quả theo mã
    only_system.sort()
    only_bank.sort()
    mismatches.sort(key=lambda tx: tx[0])

    return only_system, only_bank, mismatches


# Giải pháp 2: Sorting + Two Pointers
# Độ phức tạp O(n log n)
def reconcile_v2(system, bank):
    only_system = []
    only_bank = []
    mismatches = []

    # Sắp xếp bản sao, không thay đổi sổ gốc
    system_sorted = sorted(system, key=lambda tx: tx[0])
    bank_sorted = sorted(bank, key=lambda tx: tx[0])

    i = 0
    j = 0

    # Duyệt đồng thời hai sổ
    while i < len(system_sorted) and j < len(bank_sorted):
        system_tx = system_sorted[i]
        bank_tx = bank_sorted[j]

        system_code = system_tx[0]
        bank_code = bank_tx[0]

        # Hai giao dịch cùng mã
        if system_code == bank_code:

            # Kiểm tra lệch số tiền
            if system_tx[1] != bank_tx[1]:
                mismatches.append((
                    system_code,
                    system_tx[1],
                    bank_tx[1]
                ))

            i += 1
            j += 1

        # Chỉ có ở hệ thống
        elif system_code < bank_code:
            only_system.append(system_code)
            i += 1

        # Chỉ có ở ngân hàng
        else:
            only_bank.append(bank_code)
            j += 1

    # Xử lý phần còn lại của sổ hệ thống
    while i < len(system_sorted):
        only_system.append(system_sorted[i][0])
        i += 1

    # Xử lý phần còn lại của sổ ngân hàng
    while j < len(bank_sorted):
        only_bank.append(bank_sorted[j][0])
        j += 1

    return only_system, only_bank, mismatches


# Đo thời gian hai giải pháp
def benchmark(sizes=(1000, 2000, 4000), number=3):
    results = []

    for n in sizes:
        system, bank = make_big_books(n)

        time_v1 = timeit.timeit(
            lambda: reconcile_v1(system, bank),
            number=number
        )

        time_v2 = timeit.timeit(
            lambda: reconcile_v2(system, bank),
            number=number
        )

        ms_v1 = time_v1 / number * 1000
        ms_v2 = time_v2 / number * 1000

        results.append((n, ms_v1, ms_v2))

    return results