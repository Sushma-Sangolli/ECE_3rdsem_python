"""
Problem Statement:
Create a function to check if a given string is a palindrome.

1. The function 'is_palindrome' takes a string input.
2. It ignores case and spaces while checking.
3. Returns True if the string is a palindrome, else False.
"""

def is_palindrome(s):
    """
    Checks if a string is a palindrome.

    Parameters:
        s (str): The string to check.

    Returns:
        bool: True if palindrome, False otherwise.
    """
    # Convert to lowercase and remove spaces
    s_clean = s.lower().replace(" ", "")
    
    # Check if string reads same forwards and backwards
    return s_clean == s_clean[::-1]


# Example usage
print(f"'A man a plan a canal Panama' -> {is_palindrome('A man a plan a canal Panama')}")
print(f"'Hello' -> {is_palindrome('Hello')}")
print(f"'Madam' -> {is_palindrome('Madam')}")
