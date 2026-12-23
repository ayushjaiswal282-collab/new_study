def is_armstrong_number(number):
    digits = str(number)
    len_digit = len(digits)
    total = sum(int(digit)**len_digit for digit in digits)
    return total == number
