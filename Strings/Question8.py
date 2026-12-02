'''
Write a Python program for a university portal to validate an email address entered by a student.
The email address should:
• Remove leading and trailing spaces.
• Be converted to lowercase.
• End with one of the following domains:  @snuchennai.edu.in ,  @snu.edu.in
'''

email = input("Enter email address: ")
email = email.strip()
email = email.lower()
if email.endswith(("@snuchennai.edu.in", "@snu.edu.in")):
    print("Valid email")
else:
    print("Invalid email")
