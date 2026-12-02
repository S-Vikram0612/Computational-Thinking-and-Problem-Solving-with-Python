'''
Python program to read a filename and check whether it has an allowed extension.
'''

filename = input("Enter filename: ").strip().lower()
allowed = (".pdf", ".docx", ".txt")
print("Allowed file type" if filename.endswith(allowed) else "Invalid file type")
