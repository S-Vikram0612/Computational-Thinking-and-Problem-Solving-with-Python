'''
Write a Python program to read a string and count the number of: Uppercase letters, Lowercase
letters, Digits, Special characters
'''

text = input("Enter a string: ")
upper = lower = digits = special = 0
for ch in text:
    if ch.isupper(): upper += 1
    elif ch.islower(): lower += 1
    elif ch.isdigit(): digits += 1
    else: special += 1
print("Uppercase:", upper, "Lowercase:", lower, "Digits:", digits, "Special characters:", special)
