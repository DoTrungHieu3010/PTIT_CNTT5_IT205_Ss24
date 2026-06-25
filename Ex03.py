import re

class MemberCard:
    # Class Attribute (Thuộc tính lớp) - Tỷ giá quy đổi chung toàn hệ thống
    point_value_vnd = 1000

    def __init__(self, card_id, name):
        self.card_id = card_id
        self.name = name
        # Áp dụng Đóng gói (Encapsulation) với Name Mangling
        self.__points = 0
        self.__tier = "Standard"

    # --- GETTERS (Đọc dữ liệu thuộc tính private) ---
    @property
    def points(self):
        return self.__points

    @property
    def tier(self):
        return self.__tier

    # --- INSTANCE METHODS (Phương thức đối tượng) ---
    def earn_points(self, bill_amount):
        """Chức năng 3: Tích điểm từ hóa đơn và tự động thăng hạng"""
        points_earned = bill_amount // 10000  # Lấy phần nguyên: cứ 10k được 1 điểm
        if points_earned > 0:
            self.__points += points_earned
            print(f"Khách hàng: {self.name}")
            print(f"Hóa đơn: {bill_amount:,} VNĐ")
            print(f"Số điểm được tích: {points_earned}")
            print(f"Tổng điểm hiện tại: {self.__points}")
            
            # Kiểm tra tự động thăng hạng VIP
            if self.__points >= 100 and self.__tier != "VIP":
                self.__tier = "VIP"
                print("Chúc mừng! Khách hàng đã được nâng hạng lên VIP.")
            
            print(f"Hạng thẻ hiện tại: {self.__tier}")
        else:
            print("Hóa đơn chưa đủ giá trị tối thiểu (10,000 VNĐ) để tích điểm.")

    def redeem_points(self, points_to_use):
        """Chức năng 4: Khách tiêu điểm đổi ưu đãi giảm giá"""
        # Bẫy 3: Kiểm tra điểm hợp lệ (phải > 0 và không vượt quá số điểm đang có)
        if points_to_use <= 0:
            print("Số điểm sử dụng phải lớn hơn 0!")
            return
            
        if points_to_use > self.__points:
            print("Không thể đổi điểm!")
            print("Số điểm muốn sử dụng vượt quá số điểm hiện có.")
            print(f"Điểm hiện tại của khách: {self.__points}")
            print("Điểm cũ được giữ nguyên:")
            print(f"Số điểm sau giao dịch: {self.__points}")
            return

        # Thực hiện trừ điểm và tính toán tiền giảm giá dựa trên thuộc tính Class
        self.__points -= points_to_use
        discount_amount = points_to_use * MemberCard.point_value_vnd
        
        print(f"Đã trừ {points_to_use} điểm.")
        print(f"Khách hàng được giảm giá {discount_amount:,} VNĐ vào hóa đơn!")
        print(f"Số điểm còn lại: {self.__points}")
        print(f"Hạng thẻ hiện tại: {self.__tier}")

    # --- CLASS METHOD ---
    @classmethod
    def update_point_value(cls, new_value):
        """Chức năng 5: Cập nhật tỷ giá quy đổi điểm cấp hệ thống"""
        cls.point_value_vnd = new_value

    # --- STATIC METHOD ---
    @staticmethod
    def is_valid_card_id(card_id):
        """Bẫy 2: Kiểm tra định dạng mã thẻ (Phải là RC + đúng 2 chữ số)"""
        # Sử dụng Regular Expression để kiểm tra khớp hoàn toàn khuôn mẫu RCxx hay không
        return bool(re.match(r"^RC\d{2}$", card_id))


# ==================== LUỒNG CHƯƠNG TRÌNH CHÍNH (MAIN FLOW) ====================
def main():
    # Cơ sở dữ liệu tạm thời lưu trữ danh sách các Object MemberCard
    cards_database = [
        # Thêm sẵn một số data mẫu đúng như ví dụ của đề bài để tiện test
        MemberCard("RC01", "Nguyen Van A"),
        MemberCard("RC02", "Tran Thi B")
    ]
    # Set điểm mẫu cho data test ban đầu bằng phương thức nghiệp vụ
    cards_database[0].earn_points(1500000)  # Nguyen Van A có 150 điểm (VIP)
    cards_database[1].earn_points(200000)   # Tran Thi B có 20 điểm (Standard)

    while True:
        print("===== HỆ THỐNG THẺ THÀNH VIÊN RIKKEI COFFEE =====")
        print("1. Xem danh sách thẻ thành viên")
        print("2. Đăng ký thẻ mới")
        print("3. Khách mua hàng (Tích điểm)")
        print("4. Khách dùng điểm (Đổi ưu đãi)")
        print("5. Cập nhật tỷ giá quy đổi điểm (Hệ thống)")
        print("6. Thoát chương trình")
        print("======================================================")
        
        choice = input("Chọn chức năng (1-6): ").strip()

        # CHỨC NĂNG 1: Xem danh sách thẻ
        if choice == "1":
            print("--- DANH SÁCH THẺ THÀNH VIÊN ---")
            if not cards_database:
                print("Hệ thống chưa có thẻ thành viên nào.")
            else:
                for idx, card in enumerate(cards_database, 1):
                    # Gọi các thuộc tính ẩn qua các @property getter
                    print(f"{idx}. Mã: {card.card_id} | Tên: {card.name:<15} | Điểm: {card.points:<3} | Hạng: {card.tier}")

        # CHỨC NĂNG 2: Đăng ký thẻ mới
        elif choice == "2":
            print("--- ĐĂNG KÝ THẺ THÀNH VIÊN MỚI ---")
            card_id = input("Nhập mã thẻ: ").strip()

            # Kiểm tra định dạng mã bằng Static Method (Bẫy 2)
            if not MemberCard.is_valid_card_id(card_id):
                print("Mã thẻ không hợp lệ! Mã phải bắt đầu bằng 'RC' và theo sau bởi đúng 2 chữ số (VD: RC01).")
                continue

            # Kiểm tra xem mã thẻ có bị trùng lặp trong database hay chưa
            is_duplicate = any(card.card_id == card_id for card in cards_database)
            if is_duplicate:
                print("Mã thẻ đã tồn tại trong hệ thống!")
                print("Vui lòng kiểm tra lại.")
                continue

            name = input("Nhập tên khách hàng: ").strip().title() # Chuẩn hóa chữ cái đầu
            
            # Khởi tạo đối tượng mới và thêm vào database
            new_card = MemberCard(card_id, name)
            cards_database.append(new_card)
            
            print("Đăng ký thẻ thành viên thành công!")
            print(f"Mã thẻ: {new_card.card_id}")
            print(f"Tên khách hàng: {new_card.name}")
            print(f"Điểm ban đầu: {new_card.points}")
            print(f"Hạng thẻ: {new_card.tier}")

        # CHỨC NĂNG 3: Khách mua hàng (Tích điểm)
        elif choice == "3":
            print("--- KHÁCH MUA HÀNG - TÍCH ĐIỂM ---")
            card_id = input("Nhập mã thẻ: ").strip()
            
            # Tìm kiếm thẻ trong database
            found_card = next((card for card in cards_database if card.card_id == card_id), None)
            if not found_card:
                print("Mã thẻ không tồn tại trong hệ thống!")
                continue

            try:
                bill_amount = int(input("Nhập tổng tiền hóa đơn: ").strip())
                if bill_amount < 0:
                    print("Số tiền hóa đơn không được âm!")
                    continue
                found_card.earn_points(bill_amount)
            except ValueError:
                print("Vui lòng nhập số tiền hóa đơn bằng một số nguyên hợp lệ!")

        # CHỨC NĂNG 4: Khách dùng điểm (Đổi ưu đãi)
        elif choice == "4":
            print("--- KHÁCH DÙNG ĐIỂM - ĐỔI ƯU ĐÃI ---")
            print(f"Tỷ giá hiện tại là: 1 điểm = {MemberCard.point_value_vnd:,} VNĐ")
            card_id = input("Nhập mã thẻ: ").strip()
            
            found_card = next((card for card in cards_database if card.card_id == card_id), None)
            if not found_card:
                print("Mã thẻ không tồn tại trong hệ thống!")
                continue

            try:
                points_to_use = int(input("Nhập số điểm muốn sử dụng: ").strip())
                found_card.redeem_points(points_to_use)
            except ValueError:
                print("Vui lòng nhập số điểm là một số nguyên hợp lệ!")

        # CHỨC NĂNG 5: Cập nhật tỷ giá hệ thống
        elif choice == "5":
            print("--- CẬP NHẬT TỶ GIÁ QUY ĐỔI ĐIỂM ---")
            print(f"Tỷ giá hiện tại: 1 điểm = {MemberCard.point_value_vnd:,} VNĐ")
            
            try:
                new_value = int(input("Nhập tỷ giá mới cho 1 điểm: ").strip())
                if new_value < 0:
                    print("Tỷ giá không được phép âm!")
                    continue
                # Gọi Class Method để cập nhật đồng loạt
                MemberCard.update_point_value(new_value)
                print("Cập nhật tỷ giá thành công!")
                print(f"Tỷ giá mới: 1 điểm = {MemberCard.point_value_vnd:,} VNĐ")
            except ValueError:
                print("Vui lòng nhập tỷ giá là một số nguyên hợp lệ!")

        # CHỨC NĂNG 6: Thoát chương trình
        elif choice == "6":
            print("Cảm ơn bạn đã sử dụng hệ thống thẻ thành viên Rikkei Coffee!")
            break
        
        else:
            print("Chức năng lựa chọn không hợp lệ, vui lòng chọn từ 1 đến 6.")

if __name__ == "__main__":
    main()