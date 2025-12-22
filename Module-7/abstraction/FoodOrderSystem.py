"""
Problem Statement:
Design an Online Food Ordering System using Abstraction.

1. Create an abstract base class 'FoodOrderSystem' that defines
   essential operations for any food ordering platform such as:
   - Placing an order
   - Making a payment
   - Tracking an order
2. Ensure that all child classes implement these abstract methods.
3. Create a concrete class 'OnlineFoodDelivery' that provides
   real-time implementation of food ordering functionality.
4. Demonstrate how abstraction enforces a standard structure
   while allowing flexible implementations.
"""

from abc import ABC, abstractmethod


class FoodOrderSystem(ABC):
    """Abstract base class defining the food ordering interface."""

    @abstractmethod
    def place_order(self, item_name):
        pass

    @abstractmethod
    def make_payment(self, amount):
        pass

    @abstractmethod
    def track_order(self, order_id):
        pass


class OnlineFoodDelivery(FoodOrderSystem):
    """Concrete class implementing an online food delivery system."""

    def __init__(self):
        self.orders = {}        # Stores order details
        self.order_counter = 0

    def place_order(self, item_name):
        self.order_counter += 1
        self.orders[self.order_counter] = {
            "item": item_name,
            "status": "Preparing"
        }
        print(
            f"Order placed successfully!\n"
            f"Item     : {item_name}\n"
            f"Order ID : {self.order_counter}"
        )

    def make_payment(self, amount):
        print(f"Payment Successful: ₹{amount}")

    def track_order(self, order_id):
        if order_id in self.orders:
            order = self.orders[order_id]
            print(
                f"Order Tracking\n"
                f"Order ID : {order_id}\n"
                f"Item     : {order['item']}\n"
                f"Status   : {order['status']}"
            )
        else:
            print("Error: Invalid Order ID")


# Main execution
if __name__ == "__main__":
    delivery_app = OnlineFoodDelivery()

    delivery_app.place_order("Pizza")
    delivery_app.make_payment(250)
    delivery_app.track_order(1)
