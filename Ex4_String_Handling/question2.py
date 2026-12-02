'''
Write a Python program to read a string from the user and check whether the string is a
palindrome.
'''

text = input("Enter a string: ")
normalized = "".join(ch.lower() for ch in text if ch.isalnum())
print("Palindrome" if normalized == normalized[::-1] else "Not a palindrome")
