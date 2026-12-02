'''
Write a Python program with the following functions: count(n) – returns the number of digits in
n, is_armstrong(n) – checks whether n is an Armstrong number. The function is_armstrong()
should call count() to determine the number of digits, using only integer variables For example,
9474 is an Armstrong number because 9⁴ + 4⁴ + 7⁴ + 4⁴ = 9474.
'''

def count(n):
    n = abs(n)
    digits = 1
    while n >= 10:
        n //= 10
        digits += 1
    return digits

def is_armstrong(n):
    if n < 0: return False
    power = count(n)
    original = n
    total = 0
    if n == 0: return True
    while n > 0:
        digit = n % 10
        total += digit ** power
        n //= 10
    return total == original

number = int(input("Enter an integer: "))
print("Armstrong number" if is_armstrong(number) else "Not an Armstrong number")
