# (1) PHÂN TÍCH LỖI 
# - Dò luồng thực thi (Trace code) khi nhập số ngày công = 0:
#   + Chương trình nhận giá trị `working_days = 0`.
#   + Khối lệnh `if working_days == 0:` kiểm tra thấy điều kiện đúng (True), hệ thống in ra dòng "CẢNH BÁO: Nhân viên nghỉ cả tháng...".
#   + Lỗi bắt đầu từ đây: Dù đã cảnh báo, nhưng vì cấu trúc lệnh `if` đã kết thúc, chương trình tiếp tục chạy tuần tự xuống các dòng code bên dưới. Nó tính `bonus_amount = 0 * 200000 = 0`, sau đó hồn nhiên thực thi lệnh in gửi email "Chúc mừng nhận được 0 VNĐ".

# - Giải thích & Vấn đề về cấu trúc điều kiện trong vòng lặp:
#   + Lỗi này xảy ra do sự thiếu hụt "lệnh điều hướng" vòng lặp. Cụ thể, khối code tính tiền thưởng và gửi email đang đứng độc lập, cùng cấp thụt lề với lệnh `if`. Do đó, nó mặc định luôn luôn chạy cho mọi nhân viên, bất chấp kết quả của lệnh `if` phía trên là gì.

# - Giải pháp khắc phục:
#   + Cần bổ sung từ khóa `continue` vào bên trong khối `if`. 
#   + Lệnh `continue` có tác dụng: Lập tức ép vòng lặp dừng ngay phiên làm việc hiện tại, bỏ qua toàn bộ các dòng code còn lại phía dưới và quay ngược lên đầu để chạy tiếp chu kỳ lặp tiếp theo (xử lý nhân viên tiếp theo). Hoặc cách thứ hai là sử dụng cấu trúc `else` để bọc phần tính toán lại. Ở đây, sử dụng `continue` là tối ưu và đúng ý đồ "chuyển ngay sang nhân viên tiếp theo" nhất.


# (2) SỬA LỖI (Source code chuẩn)
print("--- HỆ THỐNG GỬI EMAIL THƯỞNG TẾT ---")

# Vòng lặp chạy đúng 3 lần cho 3 nhân viên
for employee_number in range(1, 4):
    print("--- Đang xử lý nhân viên số", employee_number, "---")
    
    # Yêu cầu kế toán nhập dữ liệu
    working_days = int(input("Nhập số ngày công trong tháng: "))
    
    # Kiểm tra điều kiện
    if working_days == 0:
        print("CẢNH BÁO: Nhân viên nghỉ cả tháng. Không xét duyệt thưởng.")
        print("--------------------------------------\n")
        
        # Bổ sung lệnh continue để điều hướng vòng lặp. 
        # Hệ thống sẽ bỏ qua đoạn code gửi email bên dưới và chuyển ngay sang người tiếp theo.
        continue 
        
    # Phần tính toán này chỉ được thực thi nếu working_days > 0
    bonus_amount = working_days * 200000
    print("-> Đã gửi Email: Chúc mừng nhận được", bonus_amount, "VNĐ tiền thưởng!")
    print("--------------------------------------\n")

print("Đã hoàn tất quá trình duyệt thưởng cho 3 nhân viên!")