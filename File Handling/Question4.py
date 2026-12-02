'''
A text file t1.txt contains alphanumeric characters. Open the file in a suitable mode that allows
both reading and writing without closing it between operations. Append lines to the file, read the
complete contents, and count the uppercase letters, lowercase letters, and digits.
'''

fh = open("t1.txt", "a+")
fh.write("Added line 123")
fh.seek(0)
contents = fh.read()
fh.close()
uppercase = 0
lowercase = 0
digits = 0
for char in contents:
    if char.isupper():
            uppercase += 1
    elif char.islower():
            lowercase += 1
    elif char.isdigit():
            digits += 1
print(contents)
print("Uppercase letters:", uppercase)
print("Lowercase letters:", lowercase)
print("Digits:", digits)
