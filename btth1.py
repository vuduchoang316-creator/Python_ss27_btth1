from abc import ABC,abstractmethod
class BaseAccount(ABC):
    bank_name = "Vietcombank"
    def __init__(self,account_number,account_owner,balance=0):
        self.account_number = account_number
        self.account_owner = account_owner
        self.__balance = balance
    @property
    def balance(self):
        return self.__balance
    
    @balance.setter
    def balance(self,amount):
            self.__balance = amount
    @abstractmethod
    def deposit(self,amount):
        pass

    @abstractmethod
    def withdraw(self,amount):
        pass
    
    def __add__(self, other):
        return self.balance + other.balance
    
    def __lt__(self, other):
        return self.balance < other.balence
    
    def __str__(self):
        return f"{self.account_number} | {self.account_owner}"
    @staticmethod 
    def validate_account_number(account_number):
        if len(account_number) == 10 and account_number.isdigit():
            return True
        return False
    
    @classmethod
    def update_bank_name(cls,new_name):
        cls.bank_name = new_name
    
class SavingsAccount(BaseAccount):
    def __init__(self, account_number, account_owner, interest_rate,balance = 0):
        super().__init__(account_number, account_owner, balance)
        self.interest_rate = interest_rate

    def deposit(self, amount):
        self.balance += amount
        return self.balance
    
    def withdraw(self, amount):
        self.balance -= amount*(1.02)
        return self.balance
    
    def apply_interesr(self):
        self.balance += self.balance*self.interest_rate
        return self.balance*self.interest_rate , self.balance

class CreditAccount(BaseAccount):
    def __init__(self, account_number, account_owner,credit_limit, balance=0):
        super().__init__(account_number, account_owner, balance)
        self.credit_limit = credit_limit

    def deposit(self, amount):
        return super().deposit(amount)
    
    def withdraw(self, amount):
        if not (self.balance - amount >= - self.credit_limit):
            print("Vượt mức tín dụng")
            return
        pass
    
class DigitalPremiumMixin:
    def cashback_reward(self, amount):
        if amount > 5000000:
            return amount * 0.01
        else:
            return 0

class HybridAccount(SavingsAccount,DigitalPremiumMixin):
    pass 

class VNPayGateway:
    def execute_pay(self, account, amount):
        print(f"[Hệ thống VNPay]: Đang kết nối tới tài khoản {account.account_number}...")

        if account.withdraw(amount):
            print("Xác thực thanh toán bằng Duck Typing thành công!")
            print(f"Tài khoản đã thanh toán hóa đơn giá trị: {amount:,} VND.")
            print(f"Số dư mới: {account.balance:,} VND.")


class ViettelMoneyGateway:
    def execute_pay(self, account, amount):
        print(f"[Hệ thống Viettel Money]: Đang kết nối tới tài khoản {account.account_number}...")

        if account.withdraw(amount):
            print("Xác thực thanh toán bằng Duck Typing thành công!")
            print(f"Tài khoản đã thanh toán hóa đơn giá trị: {amount:,} VND.")
            print(f"Số dư mới: {account.balance:,} VND.")

def process_payment(payment_gateway, account, amount):
    payment_gateway.execute_pay(account, amount)


accounts = []
current_account = None

def check_account_number(accounts,account_numder):
    for i , acc in enumerate(accounts):
        if account_numder == acc.account_number:
            return i
    return -1

def main():
    while True:
        print("""
===== VIETCOMBANK DIGIBANK PRO SIMULATOR =====
1. Mở tài khoản mới (Chọn loại tài khoản)
2. Xem thông tin & Kiểm tra thứ tự kế thừa (MRO)
3. Giao dịch Nạp / Rút tiền & Tính điểm thưởng (Đa hình)
4. Tích lũy / Áp dụng lãi suất định kỳ
5. Kiểm tra tính năng gộp tài khoản & So sánh (Overloading)
6. Thanh toán hóa đơn qua Cổng trung gian (Duck Typing)
7. Thoát chương trình
==============================================
""")    
        choice = input("Chọn chức năng (1-7): ")
        match choice:
            case '1':
                choice_type_acount = input("""1: Tiết kiệm, 2: Tín dụng, 3: Đa năng Hybrid
Chọn chức năng:""")
                if not (choice_type_acount in ['1','2','3']):
                    print("Lựa chọn không hợp lệ")
                    return
                account_number = input('Nhập số tài khoản: ')
                if not BaseAccount.validate_account_number(account_number):
                    print("Số tài khoản không hợp lệ! Phải gồm đúng 10 chữ số.")
                    return
                account_owner = input("Nhập tên chủ tài khoản: ").strip().upper()
                if choice_type_acount == '1':

                    try:
                        interest_rate = float(input("Nhập lãi xuất: "))
                        if interest_rate < 0:
                            print("Lãi xuất không hợp lệ")
                            return
                    except ValueError:
                        print("Lãi xuất không hợp lệ")
                        return
                    
                    current_account = SavingsAccount(account_number,account_owner,interest_rate)
                    print('Mở tài khoản tiết kiệm thành công')
                    print(f"Chủ tài khoản: {current_account.account_owner}")

                elif choice_type_acount =='2':

                    try:
                        credit_limit = int(input("Nhập hạn mức tín dụng: "))
                        if credit_limit < 0:
                            print("Hạn mức tín dụng không hợp lệ")
                            return
                    except ValueError:
                        print("Hạn mức tín dụng không hợp lệ")
                        return
                    
                    current_account = CreditAccount(account_number,account_owner,credit_limit)
                    print("Mở tài khoản tín dụng thành công")
                    print(f"Chủ tài khoản: {current_account.account_owner}")

                elif choice_type_acount == '3':
                    interest_rate = input("Nhập lãi xuất: ")
                    try:
                        interest_rate = float(input("Nhập lãi xuất: "))
                        if interest_rate < 0:
                            print("Lãi xuất không hợp lệ")
                            return
                    except ValueError:
                        print("Lãi xuất không hợp lệ")
                        return                    
                    current_account = HybridAccount(account_number,account_owner,interest_rate)
                    print("Mở tài khoản cao cấp thành công")
                    print(f"Chủ tài khoản: {current_account.account_owner}")
                accounts.append(current_account)
                
            case '2':
                print('--- Thông tin tài khoản hiện tại ---')
                if not current_account:
                    print("Hệ thống chưa có thông tin tài khoản. Vui lòng mở tài khoản ở Chức năng 1 trước.")
                    return
                print(f"Loại tài khoản: {current_account.__class__.__name__}")
                print(f"Ngân hàng: {BaseAccount.bank_name}")
                print(f"Số tài khoản: {current_account.account_number}")
                print(f"Chủ tài khoản: {current_account.account_owner}")
                print(f"Số dư hiện tại: {current_account.balance}")
                if current_account.__class__.__name__ != 'CreditAccount':
                    print(f"Lãi xuất: {current_account.interest_rate*100 :.2f}% / năm")
                else:
                    print(f"Hạn mức tín dụng: {current_account.credit_limit :,} VND")
            case '3':
                choice = input("1.Nạp tiền | 2.Rút tiền: ")
                if choice not in ['1','2']:
                    print("Lựa chọn không hợp lệ")
                    return
                if choice == '1':
                    try:
                        amount = int(input("Nhập số tiền cần nạp: "))
                        if amount < 0:
                            print("Số tiền không hợp lệ")
                            return
                    except ValueError:
                        print("Số tiền không hợp lệ")
                        return
                    current_account.deposit(amount)
                    print(f"Nạp thành công: {amount :,} VND")
                elif choice =='2':
                    try:
                        amount_2 = int(input("Nhập số tiền cần rút: "))
                        if amount_2 < 0:
                            print("Số tiền nhập vào không hợp lệ")
                            return
                    except ValueError:
                        print("Số tiền không hợp lệ")
                        return 
                    current_account.withdraw(amount_2)
                    print(f"Rút thành công: {amount_2:,} VND")

            case '4':
                print("--- TÍNH LÃI ĐỊNH KÌ ---")
                print(f"Số dư trước tình lãi: {current_account.balance:,} VND")
                money_interest_rate,total_amount = current_account.apply_interesr()
                print(f"Lãi suất năm: {current_account.interest_rate*100:.2f}% / năm")
                print(f"Tiền lãi nhập được: {money_interest_rate :,} VND")
                print(f"Tổng tiền: {total_amount:,} VND")
            case '5':
                print("--- Đồng bộ tài khoản và so sánh tài khoản---")
                print(f"Tài khoản hiện tại(A): {current_account.account_owner} (Số dư: {current_account.balance :,} VND)")
                account_number = input("Chọn tài khoản đối ứng (B) từ danh sách hệ thống: ")
                if not BaseAccount.validate_account_number(account_number):
                    print("Số tài khoản không hợp lệ")
                    return
                index  =  check_account_number(accounts,account_number)

                if check_account_number(accounts,account_number) == -1:
                    print("Không tìm thấy số tài khoản đối chiếu")
                    return 
                acc = accounts[index]
                print(f"{acc.account_name} - Số dư: {acc.balance :,} VND")
                if current_account < acc:
                    print("Số dư tài khoản A nhỏ hơn số dư tài khoản B")
                else:
                    print("Số dư tài khoản B nhỏ hơn số dư tài khoản A")
                print(f"Tổng  số tiền sở hữu của 2 tài khoản: {current_account + acc}")
            case '6':
                print("--- THANH TOÁN HÓA ĐƠN QUA CỔNG TRUNG GIAN ---")
                print("1. Thanh toán qua VNPay")
                print("2. Thanh toán qua Viettel Money")

                choice = input("Chọn cổng thanh toán (1-2): ")

                amount = int(input("Nhập số tiền hóa đơn: "))

                if choice == "1":
                    gateway = VNPayGateway()

                elif choice == "2":
                    gateway = ViettelMoneyGateway()

                else:
                    print("Lựa chọn không hợp lệ!")
                    exit()

                process_payment(gateway, current_account, amount)
            case '7':
                print("Thoát chương trình")
                break
            case _:
                print('Lựa chọn không hợp lệ,vui lòng không hợp lệ')

if __name__ == "__main__":
    main()
        