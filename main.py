# main.py
"""
A simple script demonstrating division with input handling.
The original error was caused by attempting to divide an integer by a string.
We now convert the input to an integer (or raise a clear TypeError).
"""

def divide(number):
    """Divide 100 by the given number.
    Accepts strings that represent integers; otherwise raises TypeError.
    """
    try:
        # Convert to int to handle string inputs representing numbers
        num = int(number)
    except (ValueError, TypeError) as e:
        raise TypeError("unsupported operand type(s) for /: 'int' and '{}'".format(type(number).__name__)) from e
    return 100 / num

if __name__ == "__main__":
    # Prompt user for input; strip whitespace
    inpt = input("Enter a number: ").strip()
    print(divide(inpt))
