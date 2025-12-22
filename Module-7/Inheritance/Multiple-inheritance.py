# Multiple Inheritance Example: Amazon Products

# Problem Statement:
# Create an Amazon platform that sells both fashion and electronic products.

class FashionProducts:
    """Represents fashion-related products."""

    def __init__(self, fashion_category, brand, price):
        self.fashion_category = fashion_category
        self.brand = brand
        self.price = price

    def display_fashion_products(self):
        print("Fashion Product Details")
        print(f"Category : {self.fashion_category}")
        print(f"Brand   : {self.brand}")
        print(f"Price   : ₹{self.price}")


class ElectronicProducts:
    """Represents electronic-related products."""

    def __init__(self, device_type, warranty_years, power_usage):
        self.device_type = device_type
        self.warranty_years = warranty_years
        self.power_usage = power_usage

    def display_electronic_products(self):
        print("Electronic Product Details")
        print(f"Device Type   : {self.device_type}")
        print(f"Warranty      : {self.warranty_years} years")
        print(f"Power Usage   : {self.power_usage} watts")


class Amazon(FashionProducts, ElectronicProducts):
    """Amazon platform selling both fashion and electronic products."""

    def __init__(self, platform_name, delivery_days,
                 fashion_category, brand, price,
                 device_type, warranty_years, power_usage):

        self.platform_name = platform_name
        self.delivery_days = delivery_days

        # Initialize parent classes
        FashionProducts.__init__(self, fashion_category, brand, price)
        ElectronicProducts.__init__(self, device_type, warranty_years, power_usage)

    def display_amazon_info(self):
        print("Amazon Platform Details")
        print(f"Platform Name : {self.platform_name}")
        print(f"Delivery Time : {self.delivery_days} days")


# Object creation
amazon = Amazon(
    platform_name="Amazon India",
    delivery_days=3,
    fashion_category="Clothing",
    brand="Levi's",
    price=2999,
    device_type="Smartphone",
    warranty_years=1,
    power_usage=18
)

# Display details
amazon.display_amazon_info()
amazon.display_fashion_products()
amazon.display_electronic_products()
