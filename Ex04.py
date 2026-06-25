import re

class MenuItem:
    # Class Attribute - Phụ phí dịch vụ chung toàn hệ thống
    service_charge = 0.0

    def __init__(self, item_id, item_name, base_price):
        self.item_id = item_id
        self.item_name = item_name
        self.__base_price = 0
        self.__is_available = True  # Mặc định ban đầu là Còn hàng / Đang bán
        
        # Gọi setter để kiểm tra dữ liệu giá trị khởi tạo ban đầu
        self.base_price = base_price

    # --- ĐÓNG GÓI THUỘC TÍNH BASE_PRICE (GETTER / SETTER) ---
    @property
    def base_price(self):
        return self.__base_price

    @base_price.setter
    def base_price(self, new_price):
        # Bẫy 2: Kiểm tra nếu giá tiền âm hoặc bằng 0
        if new_price <= 0:
            print("Giá đồ uống phải lớn hơn 0!")
            print("Giá cũ được giữ nguyên.")
        else:
            self.__base_price = new_price

    # --- GETTER CHO TRẠNG THÁI BÁN (Đọc định dạng chuỗi dễ nhìn) ---
    @property
    def is_available(self):
        return "Đang bán" if self.__is_available else "HẾT HÀNG"

    # --- INSTANCE METHODS (PHƯƠNG THỨC ĐỐI TƯỢNG) ---
    def calculate_selling_price(self):
        """Tính toán giá bán niêm yết cuối cùng dựa trên phụ phí hệ thống"""
        return int(self.__base_price + (self.__base_price * MenuItem.service_charge))

    def toggle_availability(self):
        """Chức năng 3: Đảo trạng thái còn hàng/hết hàng"""
        self.__is_available = not self.__is_available
        print(f">> Đã cập nhật {self.item_name} thành {self.is_available}!")

    # --- CLASS METHOD (PHƯƠNG THỨC LỚP) ---
    @classmethod
    def update_service_charge(cls, new_rate):
        """Chức năng 5: Cập nhật phụ phí dịch vụ cấp lớp"""
        cls.service_charge = new_rate

    # --- STATIC METHOD (PHƯƠNG THỨC TĨNH) ---
    @staticmethod
    def is_valid_item_id(item_code):
        """Kiểm tra mã món: 2 chữ cái viết hoa đầu + 2 chữ số tiếp theo"""
        return bool(re.match(r"^[A-Z]{2}\d{2}$", item_code))


# ==================== LUỒNG CHƯƠNG TRÌNH CHÍNH (MAIN MENU) ====================
def main():
    # Giả lập danh sách đối tượng đồ uống ban đầu (Mock Data)
    menu_db = [
        MenuItem("CF01", "Cà Phê Đen", 30000),
        MenuItem("CF02", "Bạc Xỉu", 45000),
        MenuItem("TE01", "Trà Đào Cam Sả", 50000)
    ]

    while True:
        print("===== HỆ THỐNG QUẢN LÝ THỰC ĐƠN RIKKEI COFFEE =====")
        print("1. Xem thực đơn & Giá niêm yết")
        print("2. Thêm món mới vào menu")
        print("3. Cập nhật trạng thái (Hết hàng/Còn hàng)")
        print("4. Điều chỉnh giá gốc của món")
        print("5. Cập nhật phụ phí dịch vụ toàn hệ thống")
        print("6. Thoát chương trình")
        print("======================================================")
        
        choice = input("Chọn chức năng (1-6): ").strip()

        # CHỨC NĂNG 1: Xem thực đơn & Giá niêm yết
        if choice == "1":
            print("--- THỰC ĐƠN RIKKEI COFFEE ---")
            if not menu_db:
                print("Thực đơn trống.")
            else:
                for idx, item in enumerate(menu_db, 1):
                    # Gọi phương thức tính giá và getter để lấy thông tin hiển thị
                    selling_price = item.calculate_selling_price()
                    print(f"{idx}. Mã: {item.item_id} | Tên: {item.item_name:<15} | Trạng thái: {item.is_available:<9} | Giá niêm yết: {selling_price:,} VNĐ")

        # CHỨC NĂNG 2: Thêm món mới vào menu
        elif choice == "2":
            print("--- THÊM MÓN MỚI VÀO MENU ---")
            item_id = input("Nhập mã món: ").strip()

            # Sử dụng Static Method kiểm tra định dạng mã (Không cần tạo object trước)
            if not MenuItem.is_valid_item_id(item_id):
                print("Mã món không hợp lệ!")
                print("Mã món phải gồm 2 chữ cái in hoa và 2 chữ số. Ví dụ: CF01.")
                continue

            # Bẫy 3: Kiểm tra trùng lặp mã món trong cơ sở dữ liệu
            is_duplicate = any(item.item_id == item_id for item in menu_db)
            if is_duplicate:
                print("Mã món này đã tồn tại trong thực đơn! Vui lòng sử dụng mã khác.")
                continue

            item_name = input("Nhập tên món: ").strip()
            try:
                base_price = int(input("Nhập giá gốc: ").strip())
                if base_price <= 0:
                    print("Giá gốc khởi tạo phải lớn hơn 0!")
                    continue
                
                # Tạo đối tượng mới hợp lệ và append vào database
                new_item = MenuItem(item_id, item_name, base_price)
                menu_db.append(new_item)
                print("Thêm món mới thành công!")
            except ValueError:
                print("Giá tiền phải nhập vào là một số nguyên hợp lệ!")

        # CHỨC NĂNG 3: Cập nhật trạng thái bán (Hết hàng/Còn hàng)
        elif choice == "3":
            print("--- CẬP NHẬT TRẠNG THÁI MÓN ---")
            item_id = input("Nhập mã món cần cập nhật: ").strip()
            
            # Tìm đối tượng tương ứng trong list
            item = next((i for i in menu_db if i.item_id == item_id), None)
            if item:
                # Gọi phương thức của chính đối tượng đó để thay đổi dữ liệu bên trong
                item.toggle_availability()
            else:
                print("Mã món không tồn tại trong hệ thống!")

        # CHỨC NĂNG 4: Điều chỉnh giá gốc của món
        elif choice == "4":
            print("--- ĐIỀU CHỈNH GIÁ GỐC CỦA MÓN ---")
            item_id = input("Nhập mã món cần đổi giá: ").strip()
            
            item = next((i for i in menu_db if i.item_id == item_id), None)
            if item:
                try:
                    new_price = int(input("Nhập giá tiền mới: ").strip())
                    # Gán thông qua setter công khai để chạy logic kiểm duyệt bẫy số âm
                    item.base_price = new_price 
                    if new_price > 0:
                        print("Cập nhật giá gốc thành công!")
                except ValueError:
                    print("Vui lòng nhập giá tiền là một số nguyên!")
            else:
                print("Mã món không tồn tại trong hệ thống!")

        # CHỨC NĂNG 5: Cập nhật phụ phí dịch vụ toàn hệ thống
        elif choice == "5":
            print("--- CẬP NHẬT PHỤ PHÍ DỊCH VỤ TOÀN HỆ THỐNG ---")
            print(f"Phụ phí hiện tại: {MenuItem.service_charge * 100}%")
            try:
                new_rate = float(input("Nhập phụ phí mới. Ví dụ 0.1 tương ứng 10%: ").strip())
                if new_rate < 0:
                    print("Phụ phí không thể là số âm!")
                    continue
                # Gọi Class Method trực tiếp từ tên Lớp để thay đổi đồng loạt thuộc tính
                MenuItem.update_service_charge(new_rate)
                print("Cập nhật phụ phí dịch vụ thành công!")
            except ValueError:
                print("Vui lòng nhập định dạng số thập phân hợp lệ (ví dụ: 0.1)!")

        # CHỨC NĂNG 6: Thoát chương trình
        elif choice == "6":
            print("Cảm ơn bạn đã sử dụng hệ thống Rikkei Coffee!")
            break
        
        else:
            print("Chức năng lựa chọn không hợp lệ, vui lòng chọn từ 1 đến 6.")

if __name__ == "__main__":
    main()