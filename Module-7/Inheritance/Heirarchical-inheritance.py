"""
Problem Statement:
Create a payment system using Hierarchical Inheritance.

1. Create a base class 'Payment' that contains common payment details.
2. Create multiple derived classes such as 'UPIPayment' and 'CardPayment'
   that inherit from the same base class 'Payment'.
3. Demonstrate how different payment types use common functionality
   while implementing their own specific features.
"""

class Payment:
    """Base class representing common payment details."""

    def __init__(self, amount, currency):
        self.amount = amount
        self.currency = currency

    def display_payment_details(self):
        print("Payment Details")
        print(f"Amount   : {self.amount} {self.currency}")


class UPIPayment(Payment):
    """Derived class for UPI payments."""

    def __init__(self, amount, currency, upi_id):
        super().__init__(amount, currency)
        self.upi_id = upi_id

    def display_upi_payment(self):
        print("UPI Payment Details")
        print(f"UPI ID   : {self.upi_id}")
        print("Payment Status : Successful")


class CardPayment(Payment):
    """Derived class for card-based payments."""

    def __init__(self, amount, currency, card_type, last_four_digits):
        super().__init__(amount, currency)
        self.card_type = card_type
        self.last_four_digits = last_four_digits

    def display_card_payment(self):
        print("Card Payment Details")
        print(f"Card Type       : {self.card_type}")
        print(f"Card Last Digits: **** **** **** {self.last_four_digits}")
        print("Payment Status  : Successful")


# Main execution
if __name__ == "__main__":
    upi_payment = UPIPayment(
        amount=1200,
        currency="INR",
        upi_id="sushma@upi"
    )

    card_payment = CardPayment(
        amount=3500,
        currency="INR",
        card_type="Debit Card",
        last_four_digits=1234
    )

    print("---- UPI PAYMENT ----")
    upi_payment.display_payment_details()
    upi_payment.display_upi_payment()

    print("\n---- CARD PAYMENT ----")
    card_payment.display_payment_details()
    card_payment.display_card_payment()
