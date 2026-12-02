'''
Write a Python program to read the Python code stored in code.txt and copy it to recordcode.txt,
excluding comment lines that begin with #.
'''

fh = open("code.txt", "r")
lines = fh.readlines()
fh.close()
out_file = open("recordcode.txt", "w")
for line in lines:
    if not line.lstrip().startswith("#"):
            out_file.write(line)
out_file.close()
print("Filtered code copied to recordcode.txt")
