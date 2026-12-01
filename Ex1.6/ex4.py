
hours = float(input("Nhap so gio lam viec: "))
salary = float(input("Nhap luong moi gio: "))

if hours <= 44:
    total_salary = hours * salary
else:
    normal_salary = 44 * salary
    overtime_salary = (hours - 44) * salary * 1.5
    total_salary = normal_salary + overtime_salary

print("Luong thuc nhan:", total_salary)
