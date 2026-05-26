# (1) PHÂN TÍCH VÀ THIẾT KẾ GIẢI PHÁP
# - Phân tích Input/Output:
#   + Input: Vòng lặp yêu cầu nhập 3 lần, mỗi lần gồm: Mã nhân viên (chuỗi), Họ và tên nhân viên (chuỗi), Phòng ban công tác (chuỗi).
#   + Output: Cảnh báo lỗi (nếu vi phạm bẫy dữ liệu) HOẶC Phiếu Hồ sơ Điện tử được định dạng đẹp mắt.

# - Đề xuất giải pháp:
#   + Sử dụng vòng lặp `for` lặp đúng 3 lần (tương ứng với 3 nhân viên).
#   + Sử dụng phương thức `.strip()` của chuỗi để loại bỏ toàn bộ khoảng trắng thừa ở đầu và cuối khi kiểm tra dữ liệu.
#   + Kiểm tra tính hợp lệ: Dùng câu lệnh `if` kết hợp toán tử `or` để xét điều kiện mã nhân viên rỗng HOẶC tên rỗng.
#   + Sử dụng lệnh `continue` bên trong khối `if` lỗi để hệ thống ngay lập tức bỏ qua việc in phiếu của nhân viên lỗi này và chuyển sang thu thập dữ liệu của người tiếp theo.

# - Thiết kế thuật toán:
#   1. Khởi tạo vòng lặp chạy 3 lần (i từ 1 đến 3).
#   2. Tại mỗi vòng lặp, yêu cầu người dùng (HR) nhập Mã, Tên và Phòng ban.
#   3. Lọc dữ liệu (Edge Cases):
#      - Nếu `Mã.strip() == ""` HOẶC `Tên.strip() == ""` -> In ra thông báo `[CẢNH BÁO]...` và dùng `continue` nhảy sang vòng lặp kế tiếp.
#   4. Nếu dữ liệu an toàn đi qua được bước lọc -> In ra màn hình "Phiếu Hồ Sơ Điện Tử" theo định dạng chuẩn.
#   5. Kết thúc vòng lặp, in ra thông báo hoàn thành.


# (2) TRIỂN KHAI CODE
print("--- HỆ THỐNG KIOSK NHẬP LIỆU NHÂN SỰ SỐ ---")

# Vòng lặp lặp lại đúng 3 lần cho 3 nhân sự mới
for i in range(1, 4):
    print(f"\n--- Đang nhập liệu cho nhân viên thứ {i} ---")
    
    # Yêu cầu nhập thông tin đầu vào
    employee_id = input("Nhập Mã nhân viên (VD: NV001): ")
    full_name = input("Nhập Họ và tên nhân viên: ")
    department = input("Nhập Phòng ban công tác: ")
    
    # Xử lý Edge cases: Bẫy bỏ trống hoặc dữ liệu rác (chỉ chứa khoảng trắng)
    if employee_id.strip() == "" or full_name.strip() == "":
        print("[CẢNH BÁO] Dữ liệu tên hoặc mã không hợp lệ! Hủy bỏ tạo hồ sơ cho nhân viên này.")
        # Dùng continue để kết thúc sớm vòng lặp hiện tại, chuyển ngay sang nhân viên tiếp theo
        continue 
    
    # In Phiếu Hồ sơ Điện tử nếu dữ liệu hoàn toàn hợp lệ
    print("\n========================================")
    print("          PHIẾU HỒ SƠ ĐIỆN TỬ")
    print("========================================")
    print(f"Mã nhân viên : {employee_id.strip().upper()}")
    print(f"Họ và tên    : {full_name.strip().title()}")
    print(f"Phòng ban    : {department.strip().title()}")
    print("========================================")

print("\n--- ĐÃ HOÀN TẤT CHƯƠNG TRÌNH KHỞI TẠO HỒ SƠ ---")