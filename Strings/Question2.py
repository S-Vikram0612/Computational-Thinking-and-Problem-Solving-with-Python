'''
Write a Python program to read a string from the user and check whether the string is a
palindrome.
'''

text = input("Enter a string: ")
normalized = text.replace(" ", "").lower()
if normalized == normalized[::-1]:
    print("Palindrome")
else:
    print("Not a palindrome")
