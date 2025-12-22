"""
Problem Statement:
Demonstrate the use of *args and **kwargs in Python.

1. *args allows a function to accept any number of positional arguments.
2. **kwargs allows a function to accept any number of keyword arguments.
3. This example calculates a summary of a shopping cart with variable items and their prices.
"""

# Function using *args and **kwargs
def shopping_summary(*items, **prices):
    """
    Prints a summary of items purchased and calculates total price.

    Parameters:
        *items: Variable number of item names (positional arguments)
        **prices: Dictionary of item prices (keyword arguments)
    """
    print("Items Purchased:")
    for item in items:
        price = prices.get(item, 0)  # get price, default 0 if not found
        print(f"- {item}: ₹{price}")
    
    total = sum(prices.get(item, 0) for item in items)
    print(f"Total Price: ₹{total}")


# Example usage
shopping_summary("Apple", "Banana", "Orange", Apple=50, Banana=30, Orange=40, Mango=60)
