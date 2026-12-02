'''
Write a Python program to read code.txt and display the Python keywords present in the file
using the keyword module.
'''

import keyword
fh = open("code.txt", "r")
text = fh.read()
fh.close()
words = text.split()
print("Python keywords:")
for word in words:
    if keyword.iskeyword(word):
            print(word)
