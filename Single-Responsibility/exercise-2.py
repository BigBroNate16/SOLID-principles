# class Book:
#     def __init__(self, title, author, days_borrowed: type = int):
#         self.title = title
#         self.author = author
#         self.days_borrowed = days_borrowed


# class FineCalculator():
#     def calculate_fine(self, days_borrowed):
#         if  days_borrowed > 7:
#             Fine = (Book.days_borrowed - 7 )*20
#         else:
#             Fine = 0
#         return Fine    
    


# class ReportPrinter():
#     def print_report(sel,book, fine ):
#         print(f"Book: {book}")
#         print(f"Author: {book.author}")
#         print(f"Days borrowed: {book.days_borrowed}")
#         print(f"Fine: KES {fine}")
        



# book = Book("Python Basics", "John Smith", 12)

# calculator = FineCalculator()
# printer = ReportPrinter()

# fine = calculator.calculate_fine(book.days_borrowed)

# printer.print_report(book, fine)




class Book:
    def __init__(self, title: str, author: str, days_borrowed: int):
        self.title = title
        self.author = author
        self.days_borrowed = days_borrowed


class FineCalculator:
    def calculate_fine(self, days_borrowed):
        if days_borrowed > 7:
            fine = (days_borrowed - 7) * 20
        else:
            fine = 0

        return fine


class ReportPrinter:
    def print_report(self, book, fine):
        print(f"Book: {book.title}")
        print(f"Author: {book.author}")
        print(f"Days borrowed: {book.days_borrowed}")
        print(f"Fine: KES {fine}")


book = Book("Python Basics", "John Smith", 12)

calculator = FineCalculator()
printer = ReportPrinter()

fine = calculator.calculate_fine(book.days_borrowed)

printer.print_report(book, fine)