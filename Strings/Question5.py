'''
Write a Python program to check whether a given password is strong. A password is considered
strong if it contains:
• At least 8 characters
• At least one uppercase letter
• At least one lowercase letter
• At least one digit
• At least one special character
Display the requirements that are missing if the password is weak.
'''

password = input("Enter password: ")
checks = [(len(password) >= 8, "At least 8 characters"), (any(c.isupper() for c in password), "At least one uppercase letter"), (any(c.islower() for c in password), "At least one lowercase letter"), (any(c.isdigit() for c in password), "At least one digit"), (any(not c.isalnum() for c in password), "At least one special character")]
missing = [label for ok, label in checks if not ok]
if missing:
    print("Weak password. Missing:")
    for item in missing: print("-", item)
else: print("Strong password")
