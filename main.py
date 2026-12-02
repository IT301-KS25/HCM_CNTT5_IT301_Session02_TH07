"""Chương trình menu dòng lệnh đối soát VNPAY. Chạy: python main.py"""
from doi_soat import make_books, money, add_tx, summary, reconcile_v1, reconcile_v2, benchmark

SIZES = (1000, 2000, 4000)


def show_menu():
    """In menu chính."""
    print()
    print("===== VNPAY - ĐỐI SOÁT CUỐI NGÀY =====")
    print("1. Xem tóm tắt hai sổ")
    print("2. Thêm giao dịch")
    print("3. Đối soát")
    print("4. Đo so sánh hai giải pháp")
    print("5. Thoát")


def summary_menu(system, bank):
    """Chức năng 1: mỗi sổ một dòng, số giao dịch và tổng tiền."""
    count, total = summary(system)
    print(f"Hệ thống: {count} giao dịch, tổng {money(total)}")
    count, total = summary(bank)
    print(f"Ngân hàng: {count} giao dịch, tổng {money(total)}")


def add_menu(system, bank):
    """Chức năng 2: chọn sổ, nhập mã và số tiền, in kết quả hoặc "Lỗi: <thông báo>"."""
    print("1. Sổ hệ thống  2. Sổ ngân hàng")
    choice = input("Chọn sổ: ").strip()
    if choice == "1":
        book = system
    elif choice == "2":
        book = bank
    else:
        print("Lựa chọn không hợp lệ.")
        return

    code_text = input("Mã giao dịch: ")
    amount_text = input("Số tiền: ")
    try:
        tx = add_tx(book, code_text, amount_text)
    except ValueError as error:
        print(f"Lỗi: {error}")
        return
    print(f"Đã thêm {tx[0]} {money(tx[1])}. Sổ có {len(book)} giao dịch.")


def join_codes(codes):
    """Nối các mã bằng dấu phẩy; list rỗng thì trả "(không có)"."""
    if len(codes) == 0:
        return "(không có)"
    return ", ".join(codes)


def reconcile_menu(system, bank):
    """Chức năng 3: chọn giải pháp, in ba dòng nhóm."""
    print("1. Giải pháp 1  2. Giải pháp 2")
    choice = input("Chọn giải pháp: ").strip()
    if choice == "1":
        only_system, only_bank, different = reconcile_v1(system, bank)
    elif choice == "2":
        only_system, only_bank, different = reconcile_v2(system, bank)
    else:
        print("Lựa chọn không hợp lệ.")
        return

    # đổi mỗi bộ lệch tiền thành một đoạn chữ rồi nối lại
    parts = []
    for code, system_amount, bank_amount in different:
        parts.append(f"{code} hệ thống {money(system_amount)}, ngân hàng {money(bank_amount)}")
    if len(parts) == 0:
        different_text = "(không có)"
    else:
        different_text = "; ".join(parts)

    print(f"Chỉ có ở hệ thống: {join_codes(only_system)}")
    print(f"Chỉ có ở ngân hàng: {join_codes(only_bank)}")
    print(f"Lệch số tiền: {different_text}")


def benchmark_menu():
    """Chức năng 4: in bảng thời gian hai giải pháp và tỉ lệ so với n trước đó."""
    rows = benchmark(SIZES)
    print("n | giải pháp 1 (ms) | giải pháp 2 (ms)")

    previous = None  # dòng của n trước đó, dòng đầu chưa có nên không in tỉ lệ
    for n, v1_ms, v2_ms in rows:
        if previous is None:
            print(f"{n} | {v1_ms:.1f} | {v2_ms:.1f}")
        else:
            v1_ratio = v1_ms / previous[1]
            v2_ratio = v2_ms / previous[2]
            print(f"{n} | {v1_ms:.1f} (x{v1_ratio:.1f}) | {v2_ms:.1f} (x{v2_ratio:.1f})")
        previous = (n, v1_ms, v2_ms)


def main():
    """Vòng lặp menu: đọc lựa chọn 1-5; lựa chọn sai in thông báo và hỏi lại."""
    system, bank = make_books()
    while True:
        show_menu()
        choice = input("Chọn chức năng (1-5): ").strip()

        if choice == "1":
            summary_menu(system, bank)
        elif choice == "2":
            add_menu(system, bank)
        elif choice == "3":
            reconcile_menu(system, bank)
        elif choice == "4":
            benchmark_menu()
        elif choice == "5":
            print("Đã lưu biên bản đối soát. Tạm biệt!")
            break
        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")


if __name__ == "__main__":
    main()