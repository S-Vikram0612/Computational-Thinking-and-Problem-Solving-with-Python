'''
Write a recursive function fibonacci_recursive(n) to find the nth term of the Fibonacci sequence.
'''

def fibonacci_recursive(n):
    if n == 0:
            return 0
    if n == 1:
            return 1
    return fibonacci_recursive(n - 1) + fibonacci_recursive(n - 2)
n = int(input("Enter the term (n) : "))
print("Fibonacci term =", fibonacci_recursive(n))
