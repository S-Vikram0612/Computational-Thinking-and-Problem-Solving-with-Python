'''
Write a Python program to read a number and check whether it is a palindrome, using a while
loop. (For example, 121 and 1331 are palindromes, while 123 is not.)
'''

number = int(input("Enter a non-negative integer: "))
original = number
reversed_number = 0
while number > 0:
    digit = number % 10
    reversed_number = reversed_number * 10 + digit
    number //= 10
if original == reversed_number:
    print("Palindrome")
else:
    print("Not a palindrome")
