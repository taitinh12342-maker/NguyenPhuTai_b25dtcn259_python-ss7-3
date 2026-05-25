raw_data = "eMP-001; nguyen van a;0987654321;sale | Emp-002; Tran Thi B; 0912-345-678 ; mkt | EMP-003 ; le van C ; 0988abc123 ; IT"
while True:
    try:
        choice = int(input("""
                        ===== HỆ THỐNG QUẢN LÝ NHÂN SỰ =====
                        1. Hiển thị chuỗi dữ liệu gốc
                        2. Chuẩn hóa dữ liệu và in báo cáo
                        3. Tìm kiếm nhân viên theo mã ID
                        4. Thoát chương trình
                           """))
        match choice:
            case 4:
                print("đã thoát chương trình")
                break
            case 1:
                print(raw_data)
            case 2:
                employees=raw_data.split("|")
                for emp in employees:
                    part = emp.split(";")
                    emp_id= part[0].strip().upper()

                    full_name= part[1].strip().title()

                    department= part[3].strip().upper()

                    phone= part[2].strip().replace("-", "")

                    if phone.isdigit():
                        phone="******" + phone[-4:]
                    else:
                        phone= "số điện thoại không hợp lệ"
                    print("====Thông tin nhân viên====")
                    print(f"mã nhân viên: {emp_id}")
                    print(f"tên nhân viên: {full_name}")
                    print(f"phòng ban: {department}")
                    print(f"số điện thoại: {phone}")
                
            case 3:
                search_id = input("Nhập mã nhân viên cần tìm: ").strip().upper()
                employees = raw_data.split("|")
                found = False
                for emp in employees:
                    part = emp.split(";")
                    emp_id = part[0].strip().upper()
                    full_name = part[1].strip().title()
                    department = part[3].strip().upper()
                    phone = part[2].strip().replace("-", "")
                    if phone.isdigit():
                        phone = "******" + phone[-4:]
                    else:
                        phone = "Số điện thoại không hợp lệ"
                    if emp_id == search_id:
                        found = True
                        print("\n==== TÌM THẤY NHÂN VIÊN ====")
                        print(f"Mã nhân viên: {emp_id}")
                        print(f"Tên nhân viên: {full_name}")
                        print(f"Phòng ban: {department}")
                        print(f"Số điện thoại: {phone}")
                if found == False:
                    print("Không tìm thấy nhân viên")
    except ValueError:
        print("Vui lòng nhập số từ 1 đến 4")