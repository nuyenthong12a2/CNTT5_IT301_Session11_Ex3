"""Chương trình menu dòng lệnh kiểm tra mẫu in Sapo. Chạy: python main.py"""
from mau_in import make_templates, clean, check_template, is_balanced, add_template


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== SAPO - MẪU IN HÓA ĐƠN =====")
    print("1. Xem các mẫu in")
    print("2. Thêm mẫu in")
    print("3. Kiểm tra một mẫu")
    print("4. Thoát")


def view_templates(templates):
    """Chức năng 1: in các mẫu, đánh số từ 1."""
    for number, text in enumerate(templates, 1):
        print(f"{number}. {text}")


def add_new_template(templates):
    """Chức năng 2: nhập mẫu, chỉ thêm khi hợp lệ; lỗi thì in thông báo."""
    text = input("Nhập mẫu in mới: ")
    try:
        add_template(templates, text)
        print(f"Đã thêm mẫu {len(templates)}.")
    except ValueError as error:
        print(f"Lỗi: {error}")


def check_one_template():
    """Chức năng 3: menu phụ 1 (đúng/sai) hoặc 2 (chi tiết lỗi), rồi nhập mẫu cần kiểm tra."""
    print("1. Chỉ báo đúng/sai  2. Chi tiết lỗi")
    mode = input("Chọn cách kiểm tra: ").strip()
    if mode not in ("1", "2"):
        print("Lựa chọn không hợp lệ.")
        return
    try:
        text = clean(input("Mẫu in: "))
    except ValueError as error:
        print(f"Lỗi: {error}")
        return
    if mode == "1":
        print("Hợp lệ" if is_balanced(text) else "Không hợp lệ")
    else:
        error = check_template(text)
        print("Hợp lệ" if error is None else error)


def main():
    """Vòng lặp menu: đọc lựa chọn 1-4; lỗi dữ liệu in "Lỗi: <thông báo>"."""
    templates = make_templates()
    while True:
        show_menu()
        try:
            choice = input("Chọn chức năng (1-4): ").strip()
            if choice == "1":
                view_templates(templates)
            elif choice == "2":
                add_new_template(templates)
            elif choice == "3":
                check_one_template()
            elif choice == "4":
                print("Đã lưu các mẫu in. Tạm biệt!")
                break
            else:
                print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 4.")
        except EOFError:
            # hết dữ liệu nhập: thoát an toàn
            break
        except Exception as error:
            # không để chương trình dừng vì bất kỳ lỗi nào
            print(f"Lỗi: {error}")


if __name__ == "__main__":
    main()