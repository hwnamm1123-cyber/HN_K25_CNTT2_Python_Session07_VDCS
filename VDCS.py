print("-- Hệ thống đăng ký khóa học")

# nhập số lượng và loại bỏ khoảng trắng
so_luong_input = input("Nhập số lượng phiếu đăng ký cần xử lý: ").strip()

# check số nguyên dương
if not so_luong_input.isdigit() or int(so_luong_input) <= 0:
    print("số lượng phiếu đăng ký không hợp lệ")
    print("Kết thúc chương trình")
else:
    n = int(so_luong_input)
    
    for i in range(n):
        print(f"--- Nhập thông tin cho phiếu thứ {i + 1} ---")
        phieu_input = input("Định dạng (Họ tên | Tên khóa học | Mã học viên | Email): ")
        
        # tách theo tùng dấu |
        parts = phieu_input.split("|")
        
        # Check có tách đủ 4 phần dl k
        if len(parts) != 4:
            print("Dữ liệu đăng ký không hợp lệ. Bỏ qua phiếu này")
            continue 
            
        
        student_name = parts[0].strip().title()  
        course_name = parts[1].strip().title()   
        student_code = parts[2].strip().upper()   
        email = parts[3].strip().lower()         
        
        # check mail có @ không
        if "@" not in email:
            print("Email không hợp lệ. Bỏ qua phiếu này")
            continue
            
        # check > 5 phần
        if len(student_code) < 5:
            print("Mã học viên không hợp lệ. Bỏ qua phiếu này")
            continue
            

        course_slug = course_name.upper().replace(" ", "-")
        ma_xac_nhan = f"{student_code}_{course_slug}"
        
        # primt
        print("PHIẾU ĐĂNG KÝ ĐÃ CHUẨN HÓA")
        print(f"Học viên: {student_name}")
        print(f"Khóa học: {course_name}")
        print(f"Mã học viên: {student_code}")
        print(f"Email: {email}")
        print(f"Mã xác nhận: {ma_xac_nhan}")
