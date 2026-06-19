from abc import ABC, abstractmethod


class PaymentGateway(ABC):
    @abstractmethod
    def charge(self, user_id: str, amount: float) -> bool:
        pass


class BankGateway(PaymentGateway):
    def charge(self, user_id: str, amount: float) -> bool:
        print(f"[BANK] Charging {user_id} amount={amount}")
        return True


class MockGateway(PaymentGateway):
    def charge(self, user_id: str, amount: float) -> bool:
        print(f"[MOCK] Pretend charging {user_id}")
        return True


import time


class CachedGateway(PaymentGateway):
    def __init__(self):
        # cache: (user_id, amount) -> result
        self.cache = {}

    def charge(self, user_id: str, amount: float) -> bool:
        key = (user_id, amount)

        if key in self.cache:
            print("[CACHE HIT]")
            return self.cache[key]

        print("[CACHE MISS] Charging bank...")
        time.sleep(0.1)  # simulate network delay

        return True


# CORRECT LSP DESIGN
class CachedGateway(PaymentGateway):
    def __init__(self, gateway: PaymentGateway):
        self.gateway = gateway
        self.cache = {}

    def charge(self, user_id: str, amount: float) -> bool:
        key = (user_id, amount)

        if key in self.cache:
            print("[CACHE HIT]")
            return self.cache[key]

        print("[CACHE MISS]")
        result = self.gateway.charge(user_id, amount)
        self.cache[key] = result
        return result        


def process_payments(gateway: PaymentGateway):
    users = ["u1", "u2", "u1"]  # duplicate user triggers cache
    for u in users:
        print(gateway.charge(u, 100))


gateways = [
    BankGateway(),
    MockGateway(),
    CachedGateway()
]

for g in gateways:
    print("\n--- NEW GATEWAY ---")
    process_payments(g)