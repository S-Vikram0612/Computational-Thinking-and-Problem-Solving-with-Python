'''
Write a recursive function decimal_to_binary(n) to convert a positive decimal integer into its
binary representation. Example: Input: 25, Output: 11001
'''

def decimal_to_binary(n):
    if n <= 0: raise ValueError("Enter a positive integer")
    if n < 2: return str(n)
    return decimal_to_binary(n // 2) + str(n % 2)

print(decimal_to_binary(int(input("Enter a positive integer: "))))
