'''
Consider the following dictionary: student_marks = { "Arun": 85, "Priya": 92, "Kavin": 85,
"Meena": 78, "Divya": 92, "Rahul": 88 }
Write a Python program to accept a mark from the user and perform a reverse lookup to display
the names of all students who obtained that mark. If no student has the given mark, display an
appropriate message.
'''

student_marks = {
    "Arun": 85, "Priya": 92, "Kavin": 85,
    "Meena": 78, "Divya": 92, "Rahul": 88
}
mark = int(input("Enter a mark: "))
names = []
for name, student_mark in student_marks.items():
    if student_mark == mark:
            names.append(name)
if names:
    print("Students with this mark:", names)
else:
    print("No student obtained this mark")
