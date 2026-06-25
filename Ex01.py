# Việc gán trực tiếp order_table1.total_amount = 0 từ bên ngoài đang vi phạm tính chất đóng gói
# Để ngăn chặn việc truy cập và gán giá trị tự do từ bên ngoài, ta cần đổi tên thuộc tính total_amount thành __total_amount để kích hoạt cơ chế Name Mangling trong Python
# Sau khi đã che giấu thuộc tính total_amount, nếu muốn các phần khác của chương trình vẫn có thể xem được tổng tiền (chỉ đọc, không được sửa), ta cần dùng Decorator @property

# Hệ thống quản lý hóa đơn Rikkei Coffee
class CoffeeOrder:
    # Thuộc tính của lớp (Class Attribute)
    vat_rate = 0.10  # Mặc định thuế VAT là 10%

    def __init__(self, table_number):
        self.table_number = table_number
        self.__total_amount = 0  # Lỗ hổng 1: Thuộc tính public dễ bị sửa đổi

    # Phương thức thêm tiền món ăn vào hóa đơn
    def add_item(self, price):
        if price > 0:
            self.__total_amount += price

    # Tính tổng tiền khách phải trả (đã cộng VAT)
    def calculate_final_bill(self):
        return self.__total_amount + (self.__total_amount * self.vat_rate)
        
    @property
    def total_amount(self):
        return self.__total_amount
    
    # Lỗ hổng 2: Dùng Instance Method để thay đổi Class Attribute
    @classmethod
    def update_vat_rate(cls, new_rate):
        if 0 <= new_rate <= 1:
            cls.vat_rate = new_rate

# --- KỊCH BẢN KIỂM CHỨNG HỆ THỐNG ---

# Khách vào quán, hệ thống mở hóa đơn cho 2 bàn
order_table1 = CoffeeOrder("Bàn 1")
order_table2 = CoffeeOrder("Bàn 2")

# Khách gọi món
order_table1.add_item(50000)  # Bàn 1 gọi Cà phê sữa
order_table2.add_item(30000)  # Bàn 2 gọi Trà đào

print("--- Trước khi có hành vi can thiệp và cập nhật thuế ---")
print(f"Tổng tiền gốc Bàn 1: {order_table1.total_amount} VNĐ")

# 1. Thử nghiệm hành vi gian lận (Cố tình gán đè từ bên ngoài)
try:
    order_table1.total_amount = 0  # Sẽ báo lỗi AttributeError vì không có setter
except AttributeError:
    print("[BẢO MẬT] Từ chối hành vi gán đè tổng tiền từ bên ngoài!")

# Thử gán thông qua cơ chế cũ (sẽ tạo một thuộc tính runtime khác chứ không làm mất tiền gốc)
order_table1.__total_amount = 0 

# 2. Quản lý chi nhánh cập nhật thuế VAT xuống 8% (0.08) thông qua Class Method
CoffeeOrder.update_vat_rate(0.08)

print("--- Kết quả sau khi xử lý bảo mật và đồng bộ thuế ---")
print(f"Tổng tiền Bàn 1 (sau VAT): {order_table1.calculate_final_bill()} VNĐ (Vẫn giữ nguyên tiền gốc 50k)")
print(f"Thuế VAT đang áp dụng cho Bàn 1: {order_table1.vat_rate * 100}%")
print(f"Thuế VAT đang áp dụng cho Bàn 2: {order_table2.vat_rate * 100}%")
