'''
Write a Python program to read a string and count the number of: Uppercase letters, Lowercase
letters, Digits, Special characters
'''

text = input("Enter a string: ")
uppercase = lowercase = digits = special = 0
for character in text:
    if character.isupper():
            uppercase += 1
    elif character.islower():
            lowercase += 1
    elif character.isdigit():
            digits += 1
    elif not character.isspace():
            special += 1
print("Uppercase =", uppercase)
print("Lowercase =", lowercase)
print("Digits =", digits)
print("Special characters =", special)
