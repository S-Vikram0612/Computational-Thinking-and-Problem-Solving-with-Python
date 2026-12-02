'''
Write a Python program to read a number and check whether it is a palindrome, using a while
loop. (For example, 121 and 1331 are palindromes, while 123 is not.)
'''

number = int(input("Enter a number: "))
original = number
remaining = abs(number)
reversed_number = 0
while remaining > 0:
    reversed_number = reversed_number * 10 + remaining % 10
    remaining //= 10
if original >= 0 and original == reversed_number:
    print("Palindrome")
else:
    print("Not a palindrome")
