'''
Write a program to compute the sum of each of the following series up to n terms:
a) 2 + 4 + 6 + ··· + n terms
b) 1 + x²/2 + x³/3 + ··· + xⁿ/n
c) x − x²/2 + x³/3 − x⁴/4 + ··· up to n terms
'''

n = int(input("Enter number of terms n: "))
if n <= 0:
    raise ValueError("n must be positive")
sum_a = sum(2 * i for i in range(1, n + 1))
print("Sum of series (a) =", sum_a)
x = float(input("Enter x for series (b): "))
sum_b = 1.0 + sum(x ** i / i for i in range(2, n + 1))
print("Sum of series (b) =", sum_b)
x = float(input("Enter x for series (c): "))
sum_c = sum((1 if i % 2 else -1) * x ** i / i for i in range(1, n + 1))
print("Sum of series (c) =", sum_c)
