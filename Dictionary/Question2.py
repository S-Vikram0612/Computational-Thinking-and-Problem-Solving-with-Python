'''
Consider the following dictionary:
student = {"Name": "Priya", "Age": 19, "Department": "CSE", "Mark": 92}
a) Display all keys and values separately.
b) Display all key-value pairs using items().
c) Use a for loop to display each entry in the format Name : Priya.
'''

student = {"Name": "Priya", "Age": 19, "Department": "CSE", "Mark": 92}
print("Keys:", student.keys())
print("Values:", student.values())
print("Items:", student.items())
for key, value in student.items():
    print(f"{key} : {value}")
