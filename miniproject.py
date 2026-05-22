quantity_laptop = 0
quantity_phone = 0
quantity_tablet = 0

while True:
    choice = int(input("1. Xem báo cáo tồn kho \n" \
    "2. Nhập kho\n" \
    "3. Xuất kho\n" \
    "4. Cảnh báo hàng tồn kho thấp\n" \
    "5. Thoát chương trình\n" \
    "Mời bạn nhập lựa chọn: "))
    print()

    # Chuc nang 1
    if choice == 1:
        print(f"Số lượng hiện tại của Laptop ({quantity_laptop}): ", end=" ")
        for i in range(1, quantity_laptop + 1):
            print("*", end=" ")
        print()
        
        print(f"Số lượng hiện tại của Phone ({quantity_phone}): ", end=" ")
        for i in range(1, quantity_phone + 1):
            print("*", end=" ")
        print()

        print(f"Số lượng hiện tại của Tablet ({quantity_tablet}): ", end=" ")
        for i in range(1, quantity_tablet + 1):
            print("*", end=" ")
        print()
        print()

    # Chuc nang 2
    elif choice == 2:
        while True:
            input_nh = int(input("Ban muon nhap hang nao:\n1-Laptop\n2-Phone\n3-Tablet\n"
            "Nhap lua chon: "))

            if input_nh == 1:
                input_qty_laptop = int(input("Nhap so luong laptop can them: "))
                if input_qty_laptop <= 0:
                    print("So luong khong hop le\n")
                else:
                    quantity_laptop += input_qty_laptop
                    print("Da them laptop vao kho\n")
                    break

            elif input_nh == 2:
                input_qty_phone = int(input("Nhap so luong phone can them: "))
                if input_qty_phone <= 0:
                    print("So luong khong hop le\n")
                else:
                    quantity_phone += input_qty_phone
                    print("Da them phone vao kho\n")
                    break

            elif input_nh == 3:
                input_qty_tablet = int(input("Nhap so luong tablet can them: "))
                if input_qty_tablet <= 0:
                    print("So luong khong hop le\n")
                else:
                    quantity_tablet += input_qty_tablet
                    print("Da them tablet vao kho\n")
                    break

            else:
                print("Lựa chọn của bạn không hợp lệ! Vui lòng nhập lại\n")

    # Chuc nang 3
    elif choice == 3:
        while True:
            input_xh = int(input("Ban muon xuat hang nao:\n1-Laptop\n2-Phone\n3-Tablet\n"
            "Nhap lua chon: "))

            if input_xh == 1:
                input_qty_xh_laptop = int(input("Nhap so luong laptop can xuat: "))
                if input_qty_xh_laptop >= quantity_laptop:
                    print("Khong du hang\n")
                else:
                    quantity_laptop -= input_qty_xh_laptop
                    print("Da xuat laptop khoi kho\n")
                    break

            elif input_xh == 2:
                input_qty_xh_phone = int(input("Nhap so luong phone can xuat: "))
                if input_qty_xh_phone >= quantity_phone:
                    print("Khong du hang\n")
                else:
                    quantity_phone -= input_qty_xh_phone
                    print("Da xuat phone khoi kho\n")
                    break

            elif input_xh == 3:
                input_qty_xh_tablet = int(input("Nhap so luong tablet can xuat: "))
                if input_qty_xh_tablet >= quantity_tablet:
                    print("Khong du hang\n")
                else:
                    quantity_tablet -= input_qty_xh_tablet
                    print("Da xuat tablet khoi kho\n")
                    break
            else:
                print("Lựa chọn của bạn không hợp lệ! Vui lòng nhập lại\n")

    # Chuc nang 4
    elif choice == 4:
        if quantity_laptop < 10:
            print(f"[CẢNH BÁO] Mặt hàng Laptop sắp hết (Chỉ còn {quantity_laptop} sản phẩm)\n")

        if quantity_phone < 10:
            print(f"[CẢNH BÁO] Mặt hàng Phone sắp hết (Chỉ còn {quantity_phone} sản phẩm)\n")

        if quantity_tablet < 10:
            print(f"[CẢNH BÁO] Mặt hàng Tablet sắp hết (Chỉ còn {quantity_tablet} sản phẩm)\n")

    # Chuc nang 5
    elif choice == 5:
        print("Chương trình kết thúc!")
        break
    else:
        print("Lựa chọn không hợp lệ! Vui lòng nhập lại.")