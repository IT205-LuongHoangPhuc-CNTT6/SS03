# (1) PHÂN TÍCH LỖI 
# - Dò luồng thực thi của chương trình (Trace code):
#   + Lần lặp 1 (Nhân viên 1): 
#     * Biến `total_budget` được gán = 0.
#     * Nhập lương: `salary = 5000000`.
#     * Cộng dồn: `total_budget = 0 + 5000000 = 5000000`.
#   + Lần lặp 2 (Nhân viên 2): 
#     * Kịch bản lỗi xảy ra: Chương trình chạy lại dòng `total_budget = 0`. Tiền lương của người 1 (5 triệu) bị xóa sạch.
#     * Nhập lương: `salary = 4000000`.
#     * Cộng dồn: `total_budget = 0 + 4000000 = 4000000`.
#   + Lần lặp 3 (Nhân viên 3):
#     * Biến `total_budget` lại bị reset về 0 một lần nữa. Tiền lương người 2 bị xóa.
#     * Nhập lương: `salary = 6000000`.
#     * Cộng dồn: `total_budget = 0 + 6000000 = 6000000`.
#   + Kết thúc vòng lặp: In ra `total_budget` cuối cùng là 6,000,000.

# - Giải thích & Chỉ ra lỗi logic kinh điển: 
#   + Lỗi nằm ở việc đặt dòng khởi tạo biến `total_budget = 0` ở BÊN TRONG vòng lặp `for`.
#   + Việc này khiến cho mỗi lần vòng lặp quay lại từ đầu, "chiếc hộp" đựng tiền lại bị làm mới (đổ hết tiền cũ ra và bắt đầu lại bằng 0). Do đó, nó không thể cộng dồn (accumulate) dữ liệu qua các lần lặp mà chỉ giữ lại được giá trị của lần nhập cuối cùng.
#   + Giải pháp: Phải đưa "chiếc hộp" (khởi tạo biến) ra BÊN NGOÀI và đặt TRƯỚC vòng lặp.


# (2) SỬA LỖI (Source code chuẩn)
print("--- PHẦN MỀM TÍNH TỔNG QUỸ LƯƠNG ---")

# Khởi tạo "chiếc hộp" đựng tổng tiền ở NGOÀI vòng lặp để không bị reset
total_budget = 0

# Vòng lặp chạy 3 lần để nhập lương cho 3 nhân viên
for employee_number in range(1, 4):
    print("Đang xử lý nhân viên số", employee_number)
    
    # Nhập mức lương
    salary = int(input("  Nhập mức lương (VND): "))
    
    # Thực hiện thao tác cộng dồn tiền vào chiếc hộp
    # (Có thể viết gọn là: total_budget += salary)
    total_budget = total_budget + salary

# Sau khi nhập xong cả 3 người, vòng lặp kết thúc, tiến hành in tổng tiền
print(f"-> KẾT QUẢ: TỔNG NGÂN SÁCH CẦN CHUẨN BỊ LÀ: {total_budget} VND")