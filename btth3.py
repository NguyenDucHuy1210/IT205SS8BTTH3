sender_name = ""
sender_phone = ""
pickup_address = ""

receiver_name = ""
receiver_phone = ""

delivery_address = ""
note = ""
order_code = ""

while True:
    print("+" + "=" * 60 + "+")
    print("     HỆ THỐNG QUẢN LÝ VÀ CHUẨN HÓA ĐƠN GIAO HÀNG GRAB EXPRESS")
    print("+" + "=" * 60 + "+")
    print("1. Nhập dữ liệu đơn hàng và xem báo cáo thống kê")
    print("2. Chuẩn hóa mã đơn hàng")
    print("3. Ẩn số điện thoại khách hàng")
    print("4. Tìm kiếm và thay thế từ khóa trong ghi chú giao hàng")
    print("5. Thoát chương trình")

    while True:
        try:
            choice = int(input("Mời chọn chức năng: "))
            if 1 <= choice <= 5:
                break
            print("Lựa chọn không hợp lệ")
        except:
            print("Vui lòng nhập số")

    match choice:

        case 1:
            sender_name = input("- Tên người gửi: ")
            sender_phone = input("- Số điện thoại người gửi: ")
            pickup_address = input("- Địa chỉ lấy hàng: ")

            receiver_name = input("- Tên người nhận: ")
            receiver_phone = input("- Số điện thoại người nhận: ")
            delivery_address = input("- Địa chỉ giao hàng: ")

            note = input("- Ghi chú giao hàng: ")

            print("\n===== BÁO CÁO THỐNG KÊ =====")

            print(
                "Tên người gửi:",
                sender_name.strip().title()
            )

            print(
                "Tên người nhận:",
                receiver_name.strip().title()
            )

            print(
                "Địa chỉ lấy hàng:",
                " ".join(pickup_address.split())
            )

            print(
                "Địa chỉ giao hàng:",
                " ".join(delivery_address.split())
            )

            print(
                "Ghi chú giao hàng:",
                note.strip()
            )

            print(
                "Độ dài ghi chú giao hàng:",
                len(note.strip())
            )

            print(
                "Số lượng từ trong ghi chú giao hàng:",
                len(note.strip().split())
            )

            print(
                "Ghi chú giao hàng dạng chữ thường:",
                note.lower()
            )

            print(
                "Ghi chú giao hàng dạng chữ hoa:",
                note.upper()
            )

        case 2:
            order_code = input("- Nhập mã đơn hàng: ")

            print("Mã đơn hàng ban đầu:", order_code)

            order_code = order_code.strip().upper()
            order_code = "-".join(order_code.split())

            if not order_code.startswith("GRAB-"):
                order_code = "GRAB-" + order_code

            print("Mã đơn hàng sau khi chuẩn hóa:", order_code)

        case 3:

            if sender_phone == "" or receiver_phone == "":
                print("Vui lòng nhập dữ liệu đơn hàng trước")
                continue

            sender_valid = (
                sender_phone.isdigit()
                and len(sender_phone) == 10
            )

            receiver_valid = (
                receiver_phone.isdigit()
                and len(receiver_phone) == 10
            )

            if not sender_valid:
                print("Số điện thoại người gửi không hợp lệ")
                continue

            if not receiver_valid:
                print("Số điện thoại người nhận không hợp lệ")
                continue

            sender_hide = (
                sender_phone[:3]
                + "*" * 5
                + sender_phone[-2:]
            )

            receiver_hide = (
                receiver_phone[:3]
                + "*" * 5
                + receiver_phone[-2:]
            )

            print("SĐT người gửi:", sender_hide)
            print("SĐT người nhận:", receiver_hide)

        case 4:

            if note == "":
                print("Vui lòng nhập dữ liệu đơn hàng trước")
                continue

            old_word = input("- Từ khóa cần tìm: ")
            new_word = input("- Từ khóa thay thế: ")

            count = note.count(old_word)

            if count == 0:
                print("Không tìm thấy từ khóa cần tìm")
            else:
                note = note.replace(old_word, new_word)

                print("Số lần xuất hiện của từ khóa:", count)

                print("Ghi chú đơn hàng sau khi thay thế:")
                print(note)

        case 5:
            print("Đã thoát chương trình")
            break