'''
Write a Python program to read a string and a character from the user and find the number of
times the character occurs in the string without using the built-in count() method.
'''

text = input("Enter a string: ")
character = input("Enter one character: ")
if len(character) != 1: raise ValueError("Enter exactly one character")
count = 0
for ch in text:
    if ch == character: count += 1
print("Occurrences:", count)
