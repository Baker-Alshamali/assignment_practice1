def number_checker(num):
    """
    Function that checks if a number is positive, negative, or zero.
    Input: num (int or float)
    Output: string describing the number
    """
    if num > 0:
        return "The number is positive."
    elif num < 0:
        return "The number is negative."
    else:
        return "The number is zero."


def even_or_odd(num):
    """
    Function that checks if a number is even or odd.
    Input: num (int)
    Output: string saying even or odd
    """
    if num % 2 == 0:
        return "The number is even."
    else:
        return "The number is odd."


# --- Testing the functions ---
print(number_checker(5))    # Expected: positive
print(number_checker(-3))   # Expected: negative
print(number_checker(0))    # Expected: zero

print(even_or_odd(10))      # Expected: even
print(even_or_odd(7))       # Expected: odd
