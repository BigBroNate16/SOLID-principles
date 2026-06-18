# SRP Coding Challenge #3 — Employee Payroll System

# MY VERSION

# class Employee():
#     def __init__(self, name, title, salary):
#         self.name = name
#         self.title = title
#         self.salary = salary


# class CalculateTax():

#     def FindTax(salary):
#         if salary >= 100000:
#             return 0.3 * salary
#         elif salary > 50000:
#             return 0.2 * salary
#         else:
#             return 0.1 * salary


#     def FindNetSalary(salary):
#         if salary >= 100000:
#             return 0.7 * salary
#         elif salary > 50000:
#             return 0.8 * salary
#         else:
#             return 0.9 * salary



# class GenerateReport():
#     def ReportFinder(tax, netsalary):
#         print(f"Employee {employee.name}")
#         print(f"Job title: {employee.title}")
#         print(f"Gross Salary: KES {employee.salary}")
#         print(f"Tax deducted: KES {tax}")
#         print(f"Net Salary: KES {netsalary}")

# employee_name = input("Enter your name: ")
# employee_title = input("Enter the your job position: ")
# employee_salary = int(input("Enter the your salary: "))

# employee = Employee(employee_name, employee_title, employee_salary)

# tax = CalculateTax.FindTax(employee.salary)

# netsalary = CalculateTax.FindNetSalary(employee.salary)

# report = GenerateReport.ReportFinder(tax, netsalary)


# print(report)






# CHATGPT VERSION
class Employee:
    def __init__(self, name, title, salary):
        self.name = name
        self.title = title
        self.salary = salary


class TaxCalculator:

    @staticmethod
    def calculate_tax(salary):
        if salary >= 100000:
            return 0.3 * salary
        elif salary > 50000:
            return 0.2 * salary
        else:
            return 0.1 * salary

    @staticmethod
    def calculate_net_salary(salary):
        tax = TaxCalculator.calculate_tax(salary)
        return salary - tax


class ReportPrinter:

    @staticmethod
    def print_report(employee, tax, net_salary):
        print(f"Employee: {employee.name}")
        print(f"Job Title: {employee.title}")
        print(f"Gross Salary: KES {employee.salary}")
        print(f"Tax Deducted: KES {tax}")
        print(f"Net Salary: KES {net_salary}")


employee = Employee(
    input("Enter your name: "),
    input("Enter your job title: "),
    int(input("Enter your salary: "))
)

tax = TaxCalculator.calculate_tax(employee.salary)
net_salary = TaxCalculator.calculate_net_salary(employee.salary)

ReportPrinter.print_report(employee, tax, net_salary)


