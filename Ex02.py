# Hệ thống Thẻ thành viên Rikkei Coffee
class MemberCard:
    def __init__(self, customer_name, points=0):
        self.customer_name = customer_name
        # Sử dụng cơ chế Name Mangling cho points
        self.__points = 0
        
        # Gọi setter để kiểm duyệt dữ liệu ngay từ lúc khởi tạo ban đầu
        self.points = points  

    # --- ĐÓNG GÓI THUỘC TÍNH POINTS ---
    @property
    def points(self):
        """Getter: Trả về số điểm hiện tại"""
        return self.__points

    @points.setter
    def points(self, value):
        """Setter: Kiểm duyệt dữ liệu nghiêm ngặt trước khi gán"""
        if not isinstance(value, int) or value < 0:
            print("Dữ liệu điểm không hợp lệ!")
        else:
            self.__points = value

    # --- PHƯƠNG THỨC TIỆN ÍCH (STATIC METHOD) ---
    @staticmethod
    def is_eligible_for_voucher(bill_amount):
        """Kiểm tra hóa đơn có đủ điều kiện tặng Voucher không (Không cần self)"""
        return bill_amount >= 200000


# --- KỊCH BẢN KIỂM THỬ ĐÃ CẬP NHẬT ---

# Khởi tạo thẻ thành viên ban đầu hợp lệ
card1 = MemberCard("Le Van C", 100)
print(f"Khách hàng: {card1.customer_name} | Điểm hiện tại: {card1.points}")

print("-" * 40)

# 1. Thu ngân cố tình gán điểm lỗi (Hệ thống phải từ chối và giữ nguyên điểm cũ)
print("[Thử nghiệm gán điểm lỗi -50]")
card1.points = -50  # In ra thông báo lỗi

print("[Thử nghiệm gán điểm lỗi chuỗi]")
card1.points = "một trăm"  # In ra thông báo lỗi

# Kiểm tra lại số điểm (Vẫn phải giữ nguyên là 100)
print(f"Điểm sau khi thu ngân gõ lỗi: {card1.points}")

print("-" * 40)

# 2. Gọi hàm check voucher trực tiếp từ tên Class MemberCard (Không cần object)
bill = 250000
result = MemberCard.is_eligible_for_voucher(bill)

print(f"Hóa đơn {bill:,} VNĐ có được tặng Voucher không? -> {result}")