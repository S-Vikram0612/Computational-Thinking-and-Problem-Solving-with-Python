'''
Write a recursive function factorial(n) to calculate the factorial of a number. Using this function,
calculate the sum of the series: 1/1! +2/2! +3/3! +⋯+𝑛/𝑛!
'''

def factorial(n):
    if n <= 1:
            return 1
    return n * factorial(n - 1)
n = 4
series_sum = 0
for i in range(1, n + 1):
    series_sum += i / factorial(i)
print("Series sum =", series_sum)
