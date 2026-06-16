# đề bài:
# import logging
# # Cấu hình logging hệ thống
# logging.basicConfig(
#     level=logging.WARNING, # CHÚ Ý: Mức độ log hiện tại của hệ thống
#     format="%(levelname)s: %(message)s"
# )
# logger = logging.getLogger(__name__)

# def get_shipping_rate(method: str, distance: int) -> float:
#     """Trả về chi phí vận chuyển cơ sở dựa trên phương thức và khoảng cách"""
#     logger.info(f"Đang tính phí giao hàng cho phương thức {method} với khoảng cách {distance} km")
    
#     if distance <= 0:
#         # LOI RUNTIME: Thiếu raise lỗi, chỉ ghi log rồi trả về 0.0 là sai nghiệp vụ
#         logger.error("Khoảng cách vận chuyển không được nhỏ hơn hoặc bằng 0")
#         return 0.0

#     # Xác định phí cơ sở theo phương thức vận chuyển
#     if method == "standard":
#         base_rate = 15000
#     elif method == "express":
#         base_rate = 30000
#     elif method == "next_day":
#         base_rate = 50000
#     else:
#         base_rate = 20000
        
#     # Phụ thu đường xa nếu khoảng cách từ 20km trở lên
#     # LOI LOGIC: Lập trình viên vô tình viết sai công thức tính giá trị cộng dồn
#     if distance >= 20:
#         base_rate = 10000 # Đúng ra phải là cộng thêm vào phí hiện tại: base_rate += 10000
        
#     return base_rate

# def calculate_final_shipping(weight: float, distance: int, method: str) -> float:
#     """Tính tổng chi phí vận chuyển cuối cùng dựa trên trọng lượng hàng hóa"""
#     if weight < 0:
#         raise ValueError("Trọng lượng hàng hóa không được âm")
        
#     base_rate = get_shipping_rate(method, distance)
    
#     # Giả sử phí tăng thêm 2,000đ cho mỗi kg hàng hóa
#     total_cost = base_rate + (weight * 2000)
    
#     logger.warning(f"Kết quả: Tổng phí vận chuyển = {total_cost}")
#     return total_cost

# # Khúc code chạy thử của Intern (Sinh viên dùng IDE Debugger để quét qua các dòng này)
# if __name__ == "__main__":
#     calculate_final_shipping(3.5, 25, "express")   # Case kiểm tra lỗi logic biên (đường xa)
#     calculate_final_shipping(2.0, -5, "standard")  # Case kiểm tra lỗi dữ liệu đầu vào



# 1. Debugger 
# - Đặt Conditional Breakpoint tại hàm get_shipping_rate với điều kiện distance == 25. Khi chương trình dừng, xem trong bảng Variablesnthấy `base_rate` ban đầu là 30000 (do phương thức `"express"`). Sau khi chạy qua dòng `if distance >= 20:` thì `base_rate` bị đổi thành 10000 → sai logic vì bị ghi đè thay vì cộng thêm phụ thu.  
# - Dòng `logger.info(...)` không hiển thị vì mức log đang để `WARNING`, chỉ hiện log từ `WARNING` trở lên. Muốn thấy log này cần đổi `level=logging.INFO` trong `logging.basicConfig()`.  
# - Lỗi logic nằm ở dòng `base_rate = 10000`. Lập trình viên viết sai công thức, khiến phí bị giảm thay vì tăng. Khi debug thấy giá trị `base_rate` giảm rõ ràng trong tab **Watch/Variables**.

# 2. Clean Code & Khắc phục hệ thống
# - Sửa cấu hình log để hiển thị đầy đủ:  
#   ```python
#   logging.basicConfig(level=logging.INFO)
#   ```  
# - Sửa lỗi logic tính phụ thu:  
#   ```python
#   if distance >= 20:
#       base_rate += 10000
#   ```  
# - Xử lý ngoại lệ đúng chuẩn:  
#   ```python
#   if distance <= 0:
#       raise ValueError("Distance must be positive")
#   ```  

# 3. Kết quả sau khi sửa
# - Chương trình chạy đúng, hiển thị đủ log INFO.  
# - Phí vận chuyển được tính chính xác, có phụ thu cho khoảng cách xa.  
# - Dữ liệu sai (khoảng cách âm hoặc bằng 0) bị chặn bằng ngoại lệ.  
# → Hệ thống hoạt động ổn định, dễ đọc, tuân thủ Clean Code và PEP8.


# sau khi sửa:
import logging
# Cấu hình logging hệ thống
logging.basicConfig(
    level=logging.INFO, # CHÚ Ý: Mức độ log hiện tại của hệ thống
    format="%(levelname)s: %(message)s"
)
logger = logging.getLogger(__name__)

def get_shipping_rate(method: str, distance: int) -> float:
    """Trả về chi phí vận chuyển cơ sở dựa trên phương thức và khoảng cách"""
    logger.info(f"Đang tính phí giao hàng cho phương thức {method} với khoảng cách {distance} km")
    
    if distance <= 0:
        # LOI RUNTIME: Thiếu raise lỗi, chỉ ghi log rồi trả về 0.0 là sai nghiệp vụ
        raise ValueError("Distance must be positive")

    # Xác định phí cơ sở theo phương thức vận chuyển
    if method == "standard":
        base_rate = 15000
    elif method == "express":
        base_rate = 30000
    elif method == "next_day":
        base_rate = 50000
    else:
        base_rate = 20000
        
    # Phụ thu đường xa nếu khoảng cách từ 20km trở lên
    # LOI LOGIC: Lập trình viên vô tình viết sai công thức tính giá trị cộng dồn
    if distance >= 20:
        base_rate += 10000 # Đúng ra phải là cộng thêm vào phí hiện tại: base_rate += 10000
        
    return base_rate

def calculate_final_shipping(weight: float, distance: int, method: str) -> float:
    """Tính tổng chi phí vận chuyển cuối cùng dựa trên trọng lượng hàng hóa"""
    if weight < 0:
        raise ValueError("Trọng lượng hàng hóa không được âm")
        
    base_rate = get_shipping_rate(method, distance)
    
    # Giả sử phí tăng thêm 2,000đ cho mỗi kg hàng hóa
    total_cost = base_rate + (weight * 2000)
    
    logger.warning(f"Kết quả: Tổng phí vận chuyển = {total_cost}")
    return total_cost

# Khúc code chạy thử của Intern (Sinh viên dùng IDE Debugger để quét qua các dòng này)
if __name__ == "__main__":
    calculate_final_shipping(3.5, 25, "express")   # Case kiểm tra lỗi logic biên (đường xa)
    calculate_final_shipping(2.0, -5, "standard")  # Case kiểm tra lỗi dữ liệu đầu vào