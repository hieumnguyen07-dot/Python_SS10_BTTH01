cart_items = [
    ["P001", "Dien thoai iPhone 15", 1, 25000000],
    ["P002", "Op lung Silicon", 2, 150000]
]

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

    try:
        choice = int(input("Mời bạn chọn chức năng (1-5): "))
    except ValueError:
        print("Lỗi: Vui lòng nhập một số hợp lệ từ 1 đến 5!")
        continue

    if choice == 1:
        print("\n--- CHI TIET GIO HANG ---")
        print(f"{'STT':<4} | {'Mã SP':<6} | {'Tên Sản Phẩm':<22} | {'SL':<4} | {'Đơn Giá':<12} | {'Thành Tiền':<15}")
        print("-" * 80)
        
        tong_so_luong = 0
        tong_tien = 0
        
        for i, sp in enumerate(cart_items):
            ma_sp, ten_sp, sl, don_gia = sp[0], sp[1], sp[2], sp[3]
            thanh_tien = sl * don_gia
            
            tong_so_luong += sl
            tong_tien += thanh_tien
            
            print(f"{i+1:<4} | {ma_sp:<6} | {ten_sp:<22} | {sl:<4} | {don_gia:,.0f}đ{' ':>4}| {thanh_tien:,.0f}đ")
        
        print("-" * 80)
        print(f"=> Tổng số lượng sản phẩm trong giỏ: {tong_so_luong}")
        print(f"=> TỔNG TIỀN THANH TOÁN: {tong_tien:,.0f}đ")

    elif choice == 2:
        print("\n--- THÊM SẢN PHẨM MỚI ---")
        ma_sp = input("Nhập Mã sản phẩm: ").strip()
        ten_sp = input("Nhập Tên sản phẩm: ").strip()
        
        try:
            so_luong = int(input("Nhập Số lượng: "))
            don_gia = float(input("Nhập Đơn giá: "))
            
            if so_luong <= 0 or don_gia < 0:
                print("Lỗi: Số lượng phải > 0 và Đơn giá phải >= 0!")
            else:
                found = False
                for sp in cart_items:
                    if sp[0] == ma_sp:
                        sp[2] += so_luong
                        found = True
                        print(f"Đã cộng dồn thêm {so_luong} vào sản phẩm {ma_sp}.")
                        break
                
                if not found:
                    cart_items.append([ma_sp, ten_sp, so_luong, don_gia])
                    print(f"Đã thêm mới sản phẩm {ma_sp} vào giỏ hàng.")
        except ValueError:
            print("Lỗi: Số lượng và Đơn giá phải là số!")

    elif choice == 3:
        print("\n--- CẬP NHẬT SỐ LƯỢNG ---")
        ma_sp = input("Nhập Mã sản phẩm cần cập nhật: ").strip()
        
        try:
            so_luong_moi = int(input("Nhập Số lượng mới: "))
            if so_luong_moi <= 0:
                print("Lỗi: Số lượng phải lớn hơn 0!")
            else:
                found = False
                for sp in cart_items:
                    if sp[0] == ma_sp:
                        sp[2] = so_luong_moi
                        found = True
                        print(f"Đã cập nhật số lượng của {ma_sp} thành {so_luong_moi}.")
                        break
                
                if not found:
                    print("Lỗi: Mã sản phẩm không tồn tại trong giỏ hàng.")
        except ValueError:
            print("Lỗi: Số lượng phải là số nguyên!")

    elif choice == 4:
        print("\n--- XÓA SẢN PHẨM ---")
        ma_sp = input("Nhập Mã sản phẩm cần xóa: ").strip()
        
        found = False
        for i in range(len(cart_items)):
            if cart_items[i][0] == ma_sp:
                del cart_items[i]
                found = True
                print(f"Đã xóa hoàn toàn sản phẩm {ma_sp} khỏi giỏ hàng.")
                break
        
        if not found:
            print("Lỗi: Mã sản phẩm không tồn tại trong giỏ hàng.")

    elif choice == 5:
        print("\nĐang thoát chương trình... Cảm ơn bạn đã sử dụng Shopee Cart Management System!")
        break
        
    else:
        print("Lỗi: Lựa chọn không hợp lệ. Vui lòng chọn số từ 1 đến 5.")
