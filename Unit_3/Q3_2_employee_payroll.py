# Name: Bipasha Roy
# Roll Number: RU-25-10407
# Unit: 3
# Question Number: 3.2

class Employee:
    def __init__(self, emp_id, name, department, base_salary):
        self.emp_id = emp_id
        self.name = name
        self.department = department
        self.base_salary = base_salary

    def calculate_salary(self):
        return self.base_salary

    def display_info(self):
        print("ID:", self.emp_id)
        print("Name:", self.name)
        print("Department:", self.department)
        print("Monthly salary:", round(self.calculate_salary(), 2))


class FullTimeEmployee(Employee):
    def __init__(self, emp_id, name, department, base_salary, hra, da, bonus):
        super().__init__(emp_id, name, department, base_salary)
        self.hra = hra
        self.da = da
        self.bonus = bonus

    def calculate_salary(self):
        return self.base_salary + self.hra + self.da + self.bonus


class PartTimeEmployee(Employee):
    def __init__(self, emp_id, name, department, hourly_rate, hours_worked):
        super().__init__(emp_id, name, department, 0)
        self.hourly_rate = hourly_rate
        self.hours_worked = hours_worked

    def calculate_salary(self):
        return self.hourly_rate * self.hours_worked


class Intern(Employee):
    def __init__(self, emp_id, name, department, stipend, attendance_factor):
        super().__init__(emp_id, name, department, 0)
        self.stipend = stipend
        self.attendance_factor = attendance_factor

    def calculate_salary(self):
        return self.stipend * self.attendance_factor


employees = [
    FullTimeEmployee("E101", "Aarav", "IT", 30000, 5000, 3000, 2000),
    PartTimeEmployee("E102", "Meera", "HR", 300, 60),
    Intern("E103", "Rohan", "AI/ML", 10000, 0.90)
]

total_expenditure = 0

print("--- MONTHLY PAYROLL REPORT ---")
for employee in employees:
    employee.display_info()
    print("---------------------------")
    total_expenditure += employee.calculate_salary()

print("Total monthly expenditure:", round(total_expenditure, 2))
