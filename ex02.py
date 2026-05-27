# Khi nhập working_days = 0, chương trình đi vào nhánh if và in cảnh báo nhân 
# viên nghỉ cả tháng. Tuy nhiên sau khi chạy xong if, chương trình vẫn tiếp 
# tục thực thi các dòng bên dưới vì không có else, continue hoặc break.

# Do đó hệ thống vẫn: tính bonus_amount = 0 gửi email thưởng  sai logic nghiệp vụ.

# Vấn đề nằm ở cấu trúc điều kiện trong vòng lặp: phần tính thưởng và gửi email 
# không được đặt trong nhánh else, nên dù điều kiện cảnh báo xảy ra chương 
# trình vẫn tiếp tục xử lý các bước sau.

print("--- HỆ THỐNG GỬI EMAIL THƯỞNG TẾT ---")
for employee_number in range(1, 4):

    print("\n--- Đang xử lý nhân viên số", employee_number, "---")

    working_days = int(input(
        "Nhập số ngày công trong tháng: "))

    if working_days == 0:
        print("CẢNH BÁO: Nhân viên nghỉ cả tháng.")
        print("Không xét duyệt thưởng.")
        continue
    bonus_amount = working_days * 200000

    print("-> Đã gửi Email: Chúc mừng nhận được",bonus_amount,"VNĐ tiền thưởng!")
    print("Đã hoàn tất quá trình duyệt thưởng cho 3 nhân viên!")