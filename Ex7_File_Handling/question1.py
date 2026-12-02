'''
Write a Python program to read and display the contents of a text file named ebook.txt
'''

fh = open("ebook.txt", "r")
contents = fh.read()
fh.close()
print(contents)
