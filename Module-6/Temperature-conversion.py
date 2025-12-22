"""
Problem Statement:
Create a function to convert temperatures between Celsius and Fahrenheit.

1. The function 'convert_temperature' takes two parameters:
   - temp: the numeric value of the temperature
   - unit: the unit to convert to ("C" for Celsius, "F" for Fahrenheit)
2. The function returns the converted temperature value.
3. If an invalid unit is provided, the function returns None.
"""

def convert_temperature(temp, unit):
    """
    Converts temperature between Celsius and Fahrenheit.

    Parameters:
        temp (float or int): Temperature value to convert.
        unit (str): Target unit ("C" or "F").

    Returns:
        float: Converted temperature value, or None if invalid unit.
    """
    if unit == "C":
        # Convert Fahrenheit to Celsius
        return (temp - 32) * 5 / 9
    elif unit == "F":
        # Convert Celsius to Fahrenheit
        return (temp * 9 / 5) + 32
    else:
        # Invalid unit
        return None

# Example usage
print("25°C to Fahrenheit:", convert_temperature(25, "F"))
print("77°F to Celsius:", convert_temperature(77, "C"))
print("Invalid conversion:", convert_temperature(100, "K"))
