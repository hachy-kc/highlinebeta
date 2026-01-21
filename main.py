def divide(number):
    """Divide 100 by the given number, accepting int or numeric string.
    Raises TypeError if conversion fails.
    """
    # Convert string inputs to int if possible
    if isinstance(number, str):
        try:
            number = int(number)
        except ValueError:
            raise TypeError(f"Unsupported operand type for divide: '{type(number).__name__}'")
    # Ensure we have a numeric type (int or float)
    if not isinstance(number, (int, float)):
        raise TypeError(f"Unsupported operand type for divide: '{type(number).__name__}'")
    return 100 / number

if __name__ == "__main__":
    # Example usage that previously caused a TypeError
    inpt = "20"
    print(divide(inpt))
