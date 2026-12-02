'''
Write a program to compute the sum of each of the following series up to n terms:
a) 2 + 4 + 6 + ··· + n terms
b) 1 + x²/2 + x³/3 + ··· + xⁿ/n
c) x − x²/2 + x³/3 − x⁴/4 + ··· up to n terms
'''

n = int(input("Enter number of terms n: "))
sum_a = 0
for i in range(1, n + 1):
    term = 2 * i
    sum_a = sum_a + term
print("Sum of series (a) =", sum_a)
print("------------------------------------------------------------------------------------------------------")
x = float(input("Enter x: "))
n = int(input("Enter number of terms n: "))
sum_b = 1
for i in range(2, n + 1):
    term = (x ** i) / i
    sum_b = sum_b + term
print("Sum of series (b) =", sum_b)
print("------------------------------------------------------------------------------------------------------")
x = float(input("Enter x: "))
n = int(input("Enter number of terms n: "))
sum_c = 0
for i in range(1, n + 1):
    term = (x ** i) / i
    if i % 2 == 0:
            sum_c = sum_c - term
    else:
            sum_c = sum_c + term
print("Sum of series (c) =", sum_c)
