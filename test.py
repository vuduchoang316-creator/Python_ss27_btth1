class Employee:
    def __init__(self,id,name,salary_day,work_day,allowance):
        self.id = id 
        self.name = name
        self.salary_day = salary_day
        self.work_day = work_day
        self.allowance = allowance
        self.total_income = self.calculate_income()
        self.income_type = self.class_income()
        
        

    def calculate_income(self):
        self.total_income = (self.salary_day * self.work_day)+ self.allowance
        return self.total_income
    
    def class_income(self):
        if self.total_income >= 30000000:
            self.income_type = 'Cao'
        elif self.total_income >= 15000000:
            self.income_type = 'Khá'
        elif self.total_income >= 9000000:
            self.income_type = 'Trung bình'
        else:
            self.income_type = 'Thấp'
        return self.income_type
class EmployeeManager:
    def __init__(self):
        self.employees = []
    
    def check_id(self,input_id):
        for i, emp in enumerate(self.employees):
            if input_id == emp.id:
                return i
        return -1
    
    def add_employee(self):
            input_id = input("Nhập mã nhân viên: ").strip().upper()
            if not input_id:
                print("Mã nhân viên không hợp lệ")
                return
            if self.check_id(input_id) != -1:
                print("Mã nhân viên đã tồn tại")
                return 
            while True:
                input_name = input("Nhập tên nhân viên: ").strip().title()
                if not input_name:
                    print("Tên nhân viên không hợp lệ")
                    continue
                break
            while True:
                try:
                    input_salary_day = int(input("Nhập số tiền lương ngày: "))
                    if input_salary_day < 0:
                        print("Số tiền lương không hợp lệ")
                        continue
                    break
                except ValueError:
                    print("Số tiền lương không hợp lệ")
                    continue
            while True:
                try:
                    input_allowance = int(input("Nhập phụ cấp: "))
                    if input_allowance < 0:
                        print("Tiền phụ cấp không hợp lệ")
                        continue
                    break
                except ValueError:
                    print("Tiền phụ cấp không hợp lệ")
                    continue
            while True:
                try:
                    input_work_day = int(input("Nhập số ngày công: "))
                    if input_work_day < 0 or input_work_day > 31:
                        print("Số ngày công không hợp lệ")
                        continue
                    break
                except ValueError:
                    print("Số ngày công không hợp lệ")
                    continue
            emp = Employee(input_id,input_name,input_salary_day,input_work_day,input_allowance)
            self.employees.append(emp)
    
    def show_all(self):
        if not self.employees:
            print("Danh sách hiện đang trống")
            return
        print(f"{'Mã NV':<8} | {'Họ tên' :<20} | {'Lương ngày' :<10} | {'Số ngày công':<15} | {'Phụ cấp' :<15} | {'Tổng thu nhập':<20} | {'Loại Thu nhập'}")
        for emp in self.employees:
            print(f"{emp.id :<8} | {emp.name :<20} | {emp.salary_day:<10} | {emp.work_day:<15} | {emp.allowance :<15} | {emp.total_income:<20} | {emp.income_type} ")
    
    def update_employee(self):
        input_id = input("Nhập mã nhân viên: ").strip().upper()
        index = self.check_id(input_id)
        if self.check_id(input_id) == -1:
            print("Mã nhân viên không tồn tại")
            return
        while True:
                try:
                    input_salary_day = int(input("Nhập số tiền lương ngày: "))
                    if input_salary_day < 0:
                        print("Số tiền lương không hợp lệ")
                        continue
                    break
                except ValueError:
                    print("Số tiền lương không hợp lệ")
                    continue
        while True:
            try:
                input_allowance = int(input("Nhập phụ cấp: "))
                if input_allowance < 0:
                    print("Tiền phụ cấp không hợp lệ")
                    continue
                break
            except ValueError:
                print("Tiền phụ cấp không hợp lệ")
                continue
        while True:
            try:
                input_work_day = int(input("Nhập số ngày công: "))
                if input_work_day < 0 or input_work_day > 31:
                    print("Số ngày công không hợp lệ")
                    continue
                break
            except ValueError:
                print("Số ngày công không hợp lệ")
                continue
        self.employees[index] = Employee(self.employees[index].id,self.employees[index].name,input_salary_day,input_work_day,input_allowance)
        print("Cập nhật thành công")
    
    def delete_employee(self):
        try:
            input_id = input("Nhập mã nhân viên: ").strip().upper()
            if self.check_id(input_id) == -1:
                print("Mã nhân viên không tồn tại")
                return 
        except ValueError:
            print("Mã nhân viên không hợp lệ")
            return
        i =  self.check_id(input_id)
        choice = input("Bạn có chắc muốn xóa nhân viên này không? (Y/N)").strip().upper()
        if choice == 'Y':
            self.employees.pop(i)
            print("Xóa thành công")
        else:
            print("Hủy thao tác")
            return

    def search_employee(self):
        input_name = input("Nhập tên nhân viên: ").strip().lower()
        found_emp = []
        for emp in self.employees:
            if input_name in emp.name.lower():
                found_emp.append(emp)
        if not found_emp:
            print("Không tìm thấy nhân viên")
            return
        print(f"{'Mã NV':<8} | {'Họ tên' :<20} | {'Lương ngày' :<10} | {'Số ngày công':<15} | {'Phụ cấp' :<15} | {'Tổng thu nhập':<20} | {'Loại Thu nhập'}")
        for emp in found_emp:
            print(f"{emp.id :<8} | {emp.name :<20} | {emp.salary_day:<10} | {emp.work_day:<15} | {emp.allowance :<15} | {emp.total_income:<20} | {emp.income_type} ")
        
            









def main():
    employee = EmployeeManager()
    while True:
        print("""
============== MENU =============
1. Hiển thị danh sách nhân viên
2. Thêm nhân viên mới
3. Cập nhật nhân viên
4. Xóa nhân viên
5. Tìm kiếm nhân viên
6. Thoát
""")
        choice = input("Nhập lựa chọn (1-6): ")
        match choice:
            case '1':
                employee.show_all()
            case '2':
                employee.add_employee()
            case '3':
                employee.update_employee()
            case '4':
                employee.update_employee()
            case '5':
                employee.search_employee()
            case '6':
                print("Thoát chương trình")
                break
            case _:
                print("Lựa chọn không hợp lệ,vui lòng nhập lại")

if __name__ == "__main__":
    main()