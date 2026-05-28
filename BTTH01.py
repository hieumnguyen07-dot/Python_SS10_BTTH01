cart_items = [
    ["P001", "Dien thoai iPhone 15", 1, 25000000],
    ["P002", "Op lung Silicon", 2, 150000]
]

def format_currency(amount):
    """Hàm bổ trợ định dạng tiền tệ Việt Nam Đồng (đ) có dấu phẩy phân tách"""
    return f"{amount:,.0f}đ".replace(",", ".")

def display_cart():
    """Chức năng 1: Xem chi tiết giỏ hàng & Tính tổng tiền"""
    print("\n--- CHI TIẾT GIỎ HÀNG ---")
    if not cart_items:
        print("Giỏ hàng của bạn đang trống.")
        return

    header = f"{'STT':<4} | {'Mã SP':<6} | {'Tên Sản Phẩm':<25} | {'SL':<4} | {'Đơn Giá':<15} | {'Thành Tiền':<15}"
    print(header)
    print("-" * len(header))

    total_quantity = 0
    total_amount = 0

    for index, item in enumerate(cart_items, start=1):
        product_id, name, quantity, price = item
        subtotal = quantity * price
        
        total_quantity += quantity
        total_amount += subtotal

        price_str = format_currency(price)
        subtotal_str = format_currency(subtotal)

        print(f"{index:<4} | {product_id:<6} | {name:<25} | {quantity:<4} | {price_str:<15} | {subtotal_str:<15}")

    print("-" * len(header))
    print(f"⇒ Tổng số lượng sản phẩm trong giỏ: {total_quantity}")
    print(f"⇒ TỔNG TIỀN THANH TOÁN: {format_currency(total_amount)}")

def main():
    while True:
        print("\n==============================================")
        print("         SHOPEE CART MANAGEMENT SYSTEM        ")
        print("==============================================")
        print("[1] Xem chi tiết giỏ hàng & Tính tổng tiền")
        print("[2] Thêm sản phẩm mới / Cộng dồn số lượng")
        print("[3] Cập nhật số lượng của một sản phẩm")
        print("[4] Xóa sản phẩm khỏi giỏ hàng")
        print("[5] Thoát chương trình")
        print("==============================================")
        
        choice = input("Mời bạn chọn chức năng (1-5): ").strip()

        if choice == "1":
            display_cart()

        elif choice == "2":
            print("\n--- THÊM SẢN PHẨM MỚI / CỘNG DỒN SỐ LƯỢNG ---")
            product_id = input("Nhập mã sản phẩm: ").strip()
            name = input("Nhập tên sản phẩm: ").strip()
            
            try:
                quantity = int(input("Nhập số lượng: "))
                price = int(input("Nhập đơn giá: "))
                
                if quantity <= 0 or price < 0:
                    print("Lỗi: Số lượng phải > 0 và đơn giá phải >= 0. Thao tác thất bại!")
                    continue
            except ValueError:
                print("Lỗi: Số lượng và đơn giá phải nhập vào kiểu số nguyên!")
                continue

            is_exist = False
            for item in cart_items:
                if item[0].lower() == product_id.lower():
                    item[2] += quantity
                    print(f" Thống báo: Sản phẩm [{product_id}] đã tồn tại. Tự động cộng dồn thêm {quantity} sản phẩm.")
                    is_exist = True
                    break
            
            if not is_exist:
                cart_items.append([product_id, name, quantity, price])
                print(f" Thống báo: Đã thêm mới thành công sản phẩm [{product_id}] vào giỏ hàng.")

        elif choice == "3":
            print("\n--- CẬP NHẬT SỐ LƯỢNG SẢN PHẨM ---")
            product_id = input("Nhập mã sản phẩm cần sửa: ").strip()
            
            try:
                new_quantity = int(input("Nhập số lượng mới: "))
                if new_quantity <= 0:
                    print("Lỗi: Số lượng sản phẩm cập nhật phải lớn hơn 0!")
                    continue
            except ValueError:
                print("Lỗi: Số lượng phải là số nguyên hợp lệ!")
                continue

            is_exist = False
            for item in cart_items:
                if item[0].lower() == product_id.lower():
                    item[2] = new_quantity
                    print(f" Cập nhật thành công số lượng mới cho sản phẩm [{product_id}].")
                    is_exist = True
                    break
            
            if not is_exist:
                print("Lỗi: Mã sản phẩm không tồn tại trong giỏ hàng.")

        elif choice == "4":
            print("\n--- XÓA SẢN PHẨM KHỎI GIỎ HÀNG ---")
            product_id = input("Nhập mã sản phẩm muốn xóa: ").strip()
            
            is_exist = False
            for index, item in enumerate(cart_items):
                if item[0].lower() == product_id.lower():
                    deleted_item = cart_items.pop(index)
                    print(f" Đã xóa hoàn toàn sản phẩm [{deleted_item[1]}] ra khỏi giỏ hàng.")
                    is_exist = True
                    break
            
            if not is_exist:
                print("Lỗi: Mã sản phẩm không tồn tại trong giỏ hàng.")

        elif choice == "5":
            print("\n Cám ơn bạn đã sử dụng Shopee Cart Management CLI. Hẹn gặp lại!")
            break

        else:

            print("Lỗi: Lựa chọn không hợp lệ! Vui lòng nhập số từ 1 đến 5.")

if __name__ == "__main__":
    main()