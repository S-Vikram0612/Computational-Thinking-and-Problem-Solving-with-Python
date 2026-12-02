'''
Write a Python program to read a string and replace every occurrence of character a with *
without using the built-in replace() method.
Input: banana Output: b*n*n*
'''

text = input("Enter a string: ")
result = ""
for character in text:
    if character == "a":
            result += "*"
    else:
            result += character
print(result)
