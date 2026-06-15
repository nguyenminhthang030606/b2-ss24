# Gây lỗi tính toán hệ thống dễ bị gán sai dữ liệu
#Cần dùng @property để đọc và @points.setter để kiểm tra và gán giá trị
#vì không cần thuộc tính mà chỉ kiểm tra số tiền truyền vào 
#cần dùng @staticmethod 
# Khác biệt @staticmethod không tự động nhận tham số self hay cls nên hoàn toàn độc lập còn @classmethod luôn nhận tham số cls để thao tác với các biến của Class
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
        if type(value) is int and value >= 0:
            self.__points = value
        else:
            print("Dữ liệu điểm không hợp lệ!")

    def add_points(self, amount):
        if type(amount) is int and amount > 0:
            self.points += amount

    @staticmethod
    def is_eligible_for_voucher(bill_amount):
        return bill_amount >= 200000

card1 = MemberCard("Le Van C", 100)

card1.points = -50

result = MemberCard.is_eligible_for_voucher(250000)

print(f"Khách hàng: {card1.customer_name} | Điểm hiện tại: {card1.points}")
print(f"Hóa đơn 250k có được tặng Voucher không? {result}")