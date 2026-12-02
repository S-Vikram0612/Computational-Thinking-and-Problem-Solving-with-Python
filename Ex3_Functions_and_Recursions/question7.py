'''
Write a recursive function fibonacci_recursive(n) to find the nth term of the Fibonacci sequence.
'''

def fibonacci_recursive(n):
    if n < 1: raise ValueError("Use n >= 1")
    if n in (1, 2): return 1
    return fibonacci_recursive(n - 1) + fibonacci_recursive(n - 2)

n = int(input("Enter term number (starting at 1): "))
print(f"Fibonacci term {n}:", fibonacci_recursive(n))
