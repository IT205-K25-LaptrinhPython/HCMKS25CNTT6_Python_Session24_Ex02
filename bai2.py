# Hậu quả khi để points là public: Nếu không che giấu dữ liệu, bất kỳ ai cũng có thể gán 
# giá trị sai lệch (số âm, chữ thập phân, chuỗi ký tự) trực tiếp vào thuộc tính. Điều 
# này làm hỏng toàn bộ các phép toán cộng trừ điểm thưởng phía sau, gây sai lệch cơ 
# sở dữ liệu (Database) hoặc thậm chí làm crash ứng dụng hoàn toàn khi cố cộng một 
# số với một chuỗi (ví dụ: 100 + "một trăm").

# Decorator tạo "bộ lọc" gán dữ liệu: Để biến thuộc tính ẩn __points thành 
# một property có thể kiểm duyệt, ta dùng @property (để tạo hàm lấy dữ liệu - getter) 
# kết hợp với @points.setter (để tạo hàm gán dữ liệu kèm điều kiện kiểm tra).

# Sự dư thừa của tham số self trong is_eligible_for_voucher: Hàm này chỉ đơn 
# thuần nhận vào bill_amount và trả về kết quả True/False, hoàn toàn không thao 
# tác với bất kỳ dữ liệu nào của đối tượng thẻ (như tên hay điểm). Việc bắt 
# buộc dùng self khiến thu ngân phải khởi tạo một đối tượng (object) rác 
# lãng phí bộ nhớ chỉ để xài một logic chung.

# Decorator cho hàm tiện ích độc lập: Cần sử dụng @staticmethod.
# Khác biệt so với @classmethod: * @staticmethod không nhận bất kỳ tham số ngầm định 
# nào (self của instance hay cls của class). Nó hoạt động như một hàm thông thường 
# nhưng được đặt trong class để gom nhóm logic cho gọn gàng.
# @classmethod luôn tự động nhận class (thường đặt tên là cls) làm tham số đầu tiên, dùng 
# khi bạn cần truy cập/sửa đổi các thuộc tính cấp Class (Class Attributes) hoặc muốn viết 
# các hàm khởi tạo (Factory Methods).



class MemberCard:
    def __init__(self, customer_name, points=0):
        self.customer_name = customer_name
        self.__points = 0
        self.points = points

    @property
    def points(self):
        return self.__points

    @points.setter
    def points(self, value):
        if isinstance(value, int) and value >= 0:
            self.__points = value
        else:
            print("Dữ liệu điểm không hợp lệ!")

    def add_points(self, amount):
        self.points = self.points + amount

    @staticmethod
    def is_eligible_for_voucher(bill_amount):
        return bill_amount >= 200000


card1 = MemberCard("Nguyễn Văn An", 100)
card1.points = -50 
card1.points = "một trăm"
result = MemberCard.is_eligible_for_voucher(250000) 
print(f"Khách hàng: {card1.customer_name} | Điểm hiện tại: {card1.points}")
print(f"Hóa đơn 250k có được tặng Voucher không? {result}")