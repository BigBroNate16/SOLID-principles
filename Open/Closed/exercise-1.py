# # Shipping Cost System (EXTENSIBLE DESIGN)

# from abc import ABC, abstractmethod



# class ShippingMethod(ABC):
#     @abstractmethod
#     def shipping_processor(self, cost, extras):
#         pass
#     @abstractmethod
#     def final_cost( cost, extras):
#         total_cost = cost + extras
#         return total_cost

# class StandardShipping(ShippingMethod):
#     def shipping_processor(self, cost, extras):
#         self.cost = 500
#         self.extras = 0

# class ExpressShipping(ShippingMethod):
#     def shipping_processor(self, cost, extras):
#         self.cost = 500
#         self.extras = 0.5 * self.cost


# class InternationalShipping(ShippingMethod):
#     def shipping_processor(self, cost, extras):
#         self.cost = 500
#         self.extras = 1500


# CHATGPT METHOD

from abc import ABC, abstractmethod


# 1. ABSTRACTION
class ShippingMethod(ABC):

    @abstractmethod
    def calculate_cost(self):
        pass


# 2. IMPLEMENTATIONS
class StandardShipping(ShippingMethod):

    def calculate_cost(self):
        return 500


class ExpressShipping(ShippingMethod):

    def calculate_cost(self):
        return 500 + (0.5 * 500)


class InternationalShipping(ShippingMethod):

    def calculate_cost(self):
        return 500 + 1500


# 3. CALCULATOR (CLOSED FOR MODIFICATION)
class ShippingCalculator:

    def get_cost(self, shipping_method: ShippingMethod):
        return shipping_method.calculate_cost()


# 4. USAGE
shipping_type = input("Enter shipping type (standard/express/international): ")

if shipping_type == "standard":
    method = StandardShipping()
elif shipping_type == "express":
    method = ExpressShipping()
elif shipping_type == "international":
    method = InternationalShipping()
else:
    raise ValueError("Invalid shipping type")

calculator = ShippingCalculator()
cost = calculator.get_cost(method)
 
print(f"Total Shipping Cost: KES {cost}")




