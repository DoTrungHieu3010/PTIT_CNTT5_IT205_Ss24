# class MyObject:
#     pass

# class MyHome:
#     pass

# class SinhVien:
#     #cach 1: constructor mac dinh
#     def __init__(self):
#         self.name = "thd"
#         self.score = 9
#         self.school = "ptit"

#     #cach 2: constructor tu khai bao
#     # def __init__(self,name,score,school):
#     #     self.name = name
#     #     self.score = score
#     #     self.school = school

# # Đối tượng đã khởi tạo
# # sv = SinhVien()
# # print(sv.name)

# """
# Constructor mặc định <=> Tham số mặc định
# Constructor tự khai báo <=> Tham số thông thường
# """

# class SinhVien:
#     def __init__(self):
#         self.name = "thd"
#         self.score = 9
#         self.school = "ptit"
    
#     # Định nghiwac phương thức    
#     def get_information_of_student(self):
#         print(f"Tên tôi là {self.name} được {self.score} tại trường {self.school}")
        
# sv = SinhVien()
# print(sv.score)
# sv.get_information_of_student()

# """
# Thuộc tính <=> Biến
# Phương thức <=> Function(self)  
# """

# class MathOperator:
#     @staticmethod
#     def add_function(x, y):

# Ký hiệu:
#     self.<tên biến> => public
#     self._<tên> => protected
#     self.__<tên> => private

class NganHang:
    def __init__(self):
        self.name = "vib"
        self._tien_gui =  20000
        self.__so_tien_trong_tk = 300000   
        
ngan_hang = NganHang()
print(f"""
Name: {ngan_hang.name}
Tien gui: {ngan_hang._tien_gui} 
So du: {ngan_hang.__so_tien_trong_tk}     
      """)       