'''
Python program to read a filename and check whether it has an allowed extension.
'''

filename = input("Enter filename: ").strip().lower()
allowed_extensions = (".pdf", ".docx", ".txt")
if filename.endswith(allowed_extensions):
    print("Allowed file type")
else:
    print("Not an allowed file type")
