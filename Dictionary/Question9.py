'''
A college stores student details and assessment marks:
students = { "101": {"Name": "Arun", "Python": {"CAT1": 80, "CAT2": 85}, "Java": {"CAT1":
75, "CAT2": 90} }, "102": {"Name": "Priya","Python": {"CAT1": 92, "CAT2": 95}, "Java":
{"CAT1": 88, "CAT2": 91} } }
a) Display all student details.
b) Display the Python CAT1 mark of student 101.
c) Update Priya's Java CAT2 mark to 96.
d) Add a new student with registration number 103 and assessment marks.
e) Calculate the total marks obtained by each student across all four assessments.
f) Display the student who obtained the highest total.
'''

students = {
    "101": {"Name": "Arun", "Python": {"CAT1": 80, "CAT2": 85}, "Java": {"CAT1": 75,
"CAT2": 90}},
    "102": {"Name": "Priya", "Python": {"CAT1": 92, "CAT2": 95}, "Java": {"CAT1": 88,
"CAT2": 91}}
}
print("All details:", students)
print("Student 101 Python CAT1:", students["101"]["Python"]["CAT1"])
students["102"]["Java"]["CAT2"] = 96
students["103"] = {
    "Name": "Kavin", "Python": {"CAT1": 85, "CAT2": 88},
    "Java": {"CAT1": 80, "CAT2": 90}
}
totals = {}
for reg_no, details in students.items():
    total = 0
    for subject in ("Python", "Java"):
            total += details[subject]["CAT1"] + details[subject]["CAT2"]
    totals[reg_no] = total
    print(details["Name"], "total marks:", total)
top_reg = max(totals, key=totals.get)
print("Highest total:", students[top_reg]["Name"], totals[top_reg])
