'''
A text file named secret.txt contains a secret message. Write a Python program to read the
contents of secret.txt, reverse the order of the characters in the message, and write the reversed
message to a new file named decoded.txt. Finally, read and display the contents of decoded.txt.
'''

fh = open("secret.txt", "r")
message = fh.read()
fh.close()
reversed_message = message[::-1]
fh = open("decoded.txt", "w")
fh.write(reversed_message)
fh.close()
fh = open("decoded.txt", "r")
print(fh.read())
fh.close()
