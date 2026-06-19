# # OCP Challenge #2 — Payment Gateway System


# from abc import ABC, abstractmethod

# class PaymentProcessor(ABC):
#     @abstractmethod
#     def pay(self, amount):
#         pass


# class CreditCardPayment(PaymentProcessor):
#     def pay(self, amount):
#         print(f"Processing Credit Card amount of KES {amount}")


# class PayPalPayment(PaymentProcessor):
#     def pay(self, amount):
#         print(f"Processing PayPal amount of KES {amount}")


# class MpesaPayment(PaymentProcessor):
#     def pay(self, amount):
#         print(f"Processing Mpesa amount of KES {amount}")


# class GetMessage():
#     def receipt(self, paymentmethod: PaymentProcessor):
#         return paymentmethod.pay()




# payment = MpesaPayment()
# processor = GetMessage()

# processor.receipt(payment, 5000)





# CHATGPT METHOD


from abc import ABC, abstractmethod


class PaymentMethod(ABC):

    @abstractmethod
    def pay(self, amount):
        pass


class CreditCardPayment(PaymentMethod):

    def pay(self, amount):
        print(f"Processing Credit Card payment of KES {amount}")


class PayPalPayment(PaymentMethod):

    def pay(self, amount):
        print(f"Processing PayPal payment of KES {amount}")


class MpesaPayment(PaymentMethod):

    def pay(self, amount):
        print(f"Processing Mpesa payment of KES {amount}")


class PaymentProcessor:

    def process_payment(self, payment_method: PaymentMethod, amount):
        payment_method.pay(amount)


payment = MpesaPayment()

processor = PaymentProcessor()

processor.process_payment(payment, 5000)