# (1) PHÂN TÍCH & ĐỀ XUẤT GIẢI PHÁP
# - Phân tích Input/Output:
#   + Input: Số lượng nhân sự mới do chuyên viên HR nhập vào. Kiểu dữ liệu nhận được từ hàm `input()` là chuỗi (string), do đó cần phải ép kiểu sang số nguyên (Integer) bằng hàm `int()` để xử lý các phép toán so sánh.
#   + Output: 
#     * Thông báo lỗi yêu cầu nhập lại nếu rơi vào bẫy dữ liệu (<= 0).
#     * Thông báo "Ghi nhận thành công" kèm theo số lượng nhân sự nếu dữ liệu hợp lệ (> 0), sau đó thoát chương trình.

# - Đề xuất 2 giải pháp vòng lặp (Validation Loop):
#   + Giải pháp 1 (Vòng lặp vô hạn `while True` kết hợp `break`): Tạo một vòng lặp chạy liên tục. Bên trong vòng lặp, kiểm tra nếu dữ liệu nhập vào hợp lệ thì dùng lệnh `break` để chủ động phá vỡ vòng lặp.
#   + Giải pháp 2 (Vòng lặp điều kiện `while biến <= 0`): Khởi tạo một biến tạm với giá trị sai (VD: `count = 0`), sau đó dùng vòng lặp kiểm tra. Cứ chừng nào biến này còn <= 0 thì còn bắt nhập lại.

# - Lập bảng so sánh hai giải pháp:
#   | Tiêu chí | Giải pháp 1: `while True` kết hợp `break` | Giải pháp 2: Vòng lặp điều kiện `while biến <= 0` |
#   | :--- | :--- | :--- |
#   | Độ ngắn gọn của code | Ngắn gọn, tuân thủ nguyên tắc DRY (Không lặp lại code). Chỉ cần 1 dòng lệnh `input()`. | Dài hơn, thường phải viết lệnh `input()` 2 lần (một lần mồi trước vòng lặp, một lần bên trong vòng lặp) hoặc phải tạo biến rác ban đầu. |
#   | Mức độ dễ hiểu với người đọc | Hơi trừu tượng với người mới vì bắt đầu bằng "lặp vô tận". | Dễ đọc, gần với ngôn ngữ tự nhiên ("Chừng nào số lượng <= 0 thì..."). |

# - Chốt lựa chọn:
#   + Lựa chọn: Giải pháp 1 (`while True` kết hợp `break`).
#   + Giải thích lý do: Mặc dù giải pháp 2 đọc tự nhiên hơn, nhưng trong Python không có cấu trúc `do-while` (thực hiện ít nhất 1 lần rồi mới kiểm tra). Do đó, cách viết `while True` và `break` chính là tiêu chuẩn (Pythonic way) tốt nhất để xử lý bài toán "ép buộc nhập lại cho đến khi đúng", giúp mã nguồn gọn gàng và tránh lặp lại đoạn text hiển thị yêu cầu nhập liệu.


# (2) TRIỂN KHAI CODE
print("--- HỆ THỐNG KHAI BÁO NHÂN SỰ MỚI ---")

# Sử dụng Giải pháp 1: Vòng lặp while True để ép buộc người dùng nhập đúng
while True:
    # Yêu cầu nhập liệu và ép kiểu về số nguyên
    employee_count = int(input("Vui lòng nhập số lượng nhân sự mới trong tháng này: "))
    
    # Xử lý Edge Cases: Bẫy nhập số 0 hoặc số âm
    if employee_count <= 0:
        print("[LỖI] Số lượng không hợp lệ! Vui lòng nhập một con số lớn hơn 0.\n")
    else:
        # Khi số lượng > 0 (hợp lệ), in thông báo thành công
        print(f"[THÀNH CÔNG] Đã ghi nhận yêu cầu cấp phát tài sản cho {employee_count} nhân sự mới!")
        print("--- CHƯƠNG TRÌNH KẾT THÚC ---")
        
        # Dùng lệnh break để thoát khỏi vòng lặp vô hạn, kết thúc quá trình nhập liệu
        break