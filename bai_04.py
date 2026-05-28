order_list = ["GE001 - PENDING", "GE002 - DELIVERING", "GE003 - CANCELLED"]

while True:

    print("\n===== HỆ THỐNG QUẢN LÝ ĐƠN HÀNG GRAB EXPRESS =====")
    print("1. Hiển thị danh sách đơn hàng")
    print("2. Cập nhật danh sách đơn hàng")
    print("3. Thống kê đơn hàng theo trạng thái")
    print("4. Thoát chương trình")

    choice = input("\nNhập lựa chọn của bạn (1-4): ")

    match choice:
        case "1":
            if len(order_list) > 0:
                print("\nDanh sách đơn hàng hiện tại:")
                for i, value in enumerate(order_list, start=1):
                    print(f"{i}. {value}")

            else:
                print("\nDanh sách đơn hàng hiện đang trống")

        case "2":
            while True:
                print("\n--- CẬP NHẬT DANH SÁCH ĐƠN HÀNG ---")
                print("1. Thêm đơn hàng mới")
                print("2. Sửa đơn hàng theo vị trí")
                print("3. Xóa đơn hàng theo vị trí")
                print("4. Quay lại menu chính")

                choose = input("\nNhập lựa chọn của bạn (1-4): ")

                match choose:
                 
                    case "1":
                        order = input("Nhập mã đơn hàng: ").strip().upper().replace(" ","_")
                        status = input("Nhập trạng thái đơn hàng: ").strip().upper().replace(" ","_")
                        order_status = order + " - " + status
                        order_list.append(order_status)
                        print("\nĐơn hàng đã được thêm")

                    case "2":
            
                        position = input("Nhập vị trí đơn hàng cần sửa: ")
                        if not position.isdigit() :
                            print("\nVị trí không hợp lệ")
                        else:
                            position = int(position)
                            if 1 <= position <= len(order_list):
                                order = input("Nhập mã đơn hàng: ").strip().upper().replace(" ","_")
                                status = input("Nhập trạng thái đơn hàng: ").strip().upper().replace(" ","_")
                                order_status = order + " - " + status

                                order_list[position - 1] = order_status

                                print("\nĐã sửa đơn hàng thành công")

                    case "3":
                        position = input("Nhập vị trí đơn hàng cần xóa: ")
                        if not position.isdigit():
                            print("\nVị trí không hợp lệ")
                        else:
                            position = int(position)
                            if 1 <= position <= len(order_list) :
                                remove_order = order_list.pop(position - 1)
                                print("\nĐơn hàng đã được xóa")
                            else:
                                print("\nKhông tồn tại đơn hàng ở vị trí này")

                    case "4":
                        break
                    case _ :
                        print("\nLựa chọn không hợp lệ, vui lòng nhập lại")

        case "3":
            pending = 0
            delivering = 0
            completed = 0
            cancelled = 0

            for value in order_list:
                status = value.split("-")[1].strip()
                if status == "PENDING" :
                    pending += 1

                elif status == "DELIVERING":
                    delivering += 1

                elif status == "COMPLETED":
                    completed += 1

                elif status == "CANCELLED":
                    cancelled += 1

            print("\n=== THỐNG KÊ ĐƠN HÀNG ===")
            print("PENDING: ",pending) 
            print("DELIVERING: ",delivering)
            print("COMPLETED: ",completed)
            print("CANCELLED: ",cancelled)
            print("Tổng số đơn hàng: ",len(order_list))

        case "4":
            print("\nThoát chương trình!")
            break

        case _ :
            print("\nLựa chọn không hợp lệ, vui lòng chọn lại")
