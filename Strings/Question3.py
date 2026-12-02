'''
Write a Python program to read a string and a character from the user and find the number of
times the character occurs in the string without using the built-in count() method.
'''

text = input("Enter a string: ")
character = input("Enter a character: ")
occurrences = 0
for item in text:
    if item == character:
            occurrences += 1
print("Occurrences =", occurrences)
