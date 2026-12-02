'''
Write a Python program with the following functions: count(n) – returns the number of digits in
n, is_armstrong(n) – checks whether n is an Armstrong number. The function is_armstrong()
should call count() to determine the number of digits, using only integer variables For example,
9474 is an Armstrong number because 9⁴ + 4⁴ + 7⁴ + 4⁴ = 9474.
'''

def count(n):
    value = abs(n)
    digits = 0
    if value == 0:
            return 1
    while value > 0:
            digits += 1
            value //= 10
    return digits
def is_armstrong(n):
    if n < 0:
            return False
    power = count(n)
    value = n
    total = 0
    if value == 0:
            total = 0
    while value > 0:
            digit = value % 10
            total += digit ** power
            value //= 10
    return total == n
number = int(input("Enter a number : "))
print("Digit count =", count(number))
print("Armstrong number =", is_armstrong(number))
