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
has_uppercase = False
has_lowercase = False
has_digit = False
has_special = False
for character in password:
    if character.isupper():
            has_uppercase = True
    if character.islower():
            has_lowercase = True
    if character.isdigit():
            has_digit = True
    if not character.isalnum() and not character.isspace():
            has_special = True
missing = []
if len(password) < 8:
    missing.append("At least 8 characters")
if not has_uppercase:
    missing.append("An uppercase letter")
if not has_lowercase:
    missing.append("A lowercase letter")
if not has_digit:
    missing.append("A digit")
if not has_special:
    missing.append("A special character")
if len(missing) == 0:
    print("Strong password")
else:
    print("Weak password. Missing requirements:")
    for requirement in missing:
            print(requirement)
