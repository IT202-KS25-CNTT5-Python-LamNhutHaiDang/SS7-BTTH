raw_input = " nGuyen vaN aN ; 2004"
while True:
    print("===== HỆ THỐNG XỬ LÝ THÀNH VIÊN =====")
    print("1. Hiển thị chuỗi dữu liệu gốc")
    print("2. Chuẩn hóa họ tên và tính tuổi")
    print("3. Tạo mã ID và Email tự động")
    print("4. Thoát chương trình")
    print("=====================================")

    choice = input("Nhập lựa chọn của bạn (1-4): ").strip()
    
    match choice:
        case "1":
            print("\nDỮ LIỆU GỐC:")
            print(raw_input)
        
        case "2":
            part = raw_input.split(";")
            name = part[0].strip().title()
            birth_year = int(part[1].strip())
            age = 2026 - birth_year
            
            print("\n[KẾT QUẢ CHUẨN HÓA DỮ LIỆU]:")
            print(f"Họ và tên: {name}")
            print(f"Tuổi hiện tại: {age} tuổi")
            
        case "3":
            data = raw_input.split(";")
            full_name = data[0].strip()
            birth_year = data[1].strip()
            
            name_parts = full_name.split()
            first_name = name_parts[0].strip()
            middle_name = name_parts[1].strip() if len(name_parts) > 2 else ""
            last_name = name_parts[-1].strip()
            
            email = (
                first_name[0]
                + (middle_name[0] if middle_name else "")
                + last_name
                ).lower() + "@company.com"
            
            member_id = last_name.upper() + birth_year[-2:]
            
            print("\n=========================================")
            print("============THẺ THÀNH VIÊN MỚI============")
            print("=========================================")
            print(f"Họ và tên      : {full_name.title()}")
            print(f"Mã ID          : {member_id}")
            print(f"Email          : {email}")
            print("=========================================")
            
        case "4":
            print("Chương trình đã dừng!")
            break
        case _:
            print("\nLựa chọn không hợp lệ, vui lòng nhập lại\n")