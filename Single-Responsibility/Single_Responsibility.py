# # Student Report Card System using Single Responsibility principle


# class Student:
#     def __init__(self, name, marks: type= list):
#         self.name = name
#         self.marks = marks



# class GradeCalculator():
#     def calculate_marks(self, marks):
#         if len(marks) > 0:
#             Added_score = sum(marks)
#             average = Added_score / len(marks)
#         else:
#             print("Please enter your marks:")
#         return average

#     def get_grade(self, average):
#         if average >= 80:
#             Grade = "A"
#         elif average >= 70:
#             Grade = "B"
#         elif average >= 60:
#             Grade = "C"
#         elif average >= 50:
#             Grade = "D"
#         else:
#             Grade = "F"
#         return Grade

#     def get_remark(self, average):
#         if average >= 80:
#             Remark = "Excellent"
#         elif average >= 70:
#             Remark = "Very Good"
#         elif average >= 60:
#             Remark = "Good"
#         elif average >= 50:
#             Remark = "Fair"
#         else:
#             Remark = "Needs Improvement"
#         return Remark

# class ReportGenerator():
#     def generate(name, average, Grade):
#         print("===== REPORT =====")
#         print(f"Name: {name}")
#         print(f"Average: {average}")
#         print(f"Grade: {Grade}")
#         print("=================")


# class ReportSaver():
#     def save(Report):
#         print("Report saved successfully")





# Student_marks = []

# for mark in range(1,4):

#     while True:
#         try:
#             mark = int(input("Enter mark: "))
#             Student_marks.append(mark)
#             break
#         except ValueError:
#             print("Invalid mark entered.")





# class AdvancedGradeCalculator(GradeCalculator):
#     def is_honours(self, average):
#         if average >= 85:
#             return True
#         else:
#             return False

# student = Student("Nate", [80,90,70])

# print(student.calculate_marks())




class Student:
    def __init__(self, name, marks):
        self.name = name
        self.marks = marks


class GradeCalculator:
    def calculate_marks(self, marks):
        if len(marks) == 0:
            return 0

        total = sum(marks)
        average = total / len(marks)
        return average

    def get_grade(self, average):
        if average >= 80:
            return "A"
        elif average >= 70:
            return "B"
        elif average >= 60:
            return "C"
        elif average >= 50:
            return "D"
        else:
            return "F"

    def get_remark(self, average):
        if average >= 80:
            return "Excellent"
        elif average >= 70:
            return "Very Good"
        elif average >= 60:
            return "Good"
        elif average >= 50:
            return "Fair"
        else:
            return "Needs Improvement"


class ReportGenerator:
    def generate(self, student, average, grade, remark):
        print("===== REPORT =====")
        print(f"Name: {student.name}")
        print(f"Average: {average:.2f}")
        print(f"Grade: {grade}")
        print(f"Remark: {remark}")
        print("=================")


class ReportSaver:
    def save(self, report):
        print("Report saved successfully")


class AdvancedGradeCalculator(GradeCalculator):
    def is_honours(self, average):
        return average >= 85


# -------------------- USAGE --------------------

student_marks = []

for _ in range(3):
    while True:
        try:
            mark = int(input("Enter mark: "))
            student_marks.append(mark)
            break
        except ValueError:
            print("Invalid mark entered.")

student = Student("Nate", student_marks)

calculator = GradeCalculator()
average = calculator.calculate_marks(student.marks)
grade = calculator.get_grade(average)
remark = calculator.get_remark(average)
report = ReportGenerator()
report.generate(student, average, grade, remark)