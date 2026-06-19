#  LSP Coding Challenge — “Paayment System”

# DEBUGGING PROBLEM USING LSP RULE


from abc import ABC, abstractmethod

class PaymentMethod(ABC):
    @abstractmethod
    def pay(self, amount: float) -> bool:
        pass


class CardPayment(PaymentMethod):
    def __init__(self, balance):
        self.balance = balance

    def pay(self, amount: float) -> bool:
        if amount <= self.balance:
            self.balance -= amount
            print(f"Paid {amount} via Card")
            return True
        print("Card declined")
        return False


class CashPayment(PaymentMethod):
    def pay(self, amount: float) -> bool:
        print(f"Paid {amount} in cash")
        return True

# THE CRYPTO CLASS IS THE PROBLEM CHILD.....IT DOES NOT OBEY THE RULES SETOUT BY THE PARENT CLASS
# SUPPOSED TO RETURN BOOLEAN NOT A RAISE EXCEPTION ERROR
class CryptoPayment(PaymentMethod):
    def __init__(self, wallet_connected: bool):
        self.wallet_connected = wallet_connected

    def pay(self, amount: float) -> bool:
        if not self.wallet_connected:
            raise Exception("Wallet not connected")

        print(f"Paid {amount} in crypto")
        return True

# CORRECT CRYPTO CLASS
class CryptoPayment(PaymentMethod):
    def __init__(self, wallet_connected: bool):
        self.wallet_connected = wallet_connected

    def pay(self, amount: float) -> bool:
        if not self.wallet_connected:
            print("Crypto wallet not connected")
            return False

        print(f"Paid {amount} in crypto")
        return True