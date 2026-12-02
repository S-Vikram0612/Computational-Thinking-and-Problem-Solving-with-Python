'''
Write a Python program for a university portal to validate an email address entered by a student.
The email address should:
• Remove leading and trailing spaces.
• Be converted to lowercase.
• End with one of the following domains:  @snuchennai.edu.in ,  @snu.edu.in
'''

email = input("Enter email: ").strip().lower()
domains = ("@snuchennai.edu.in", "@snu.edu.in")
valid = email.endswith(domains) and email.count("@") == 1 and bool(email.split("@")[0])
print("Valid email" if valid else "Invalid email")
