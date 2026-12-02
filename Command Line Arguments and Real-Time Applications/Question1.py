'''
1. Student Examination Result Processing A college wants to develop a Python program to
process the examination marks of a student using command-line arguments.
Write a Python program to perform the following operations:
a) Accept the student's name, register number and marks in three subjects through
command-line arguments.
b) Display the student details and the marks entered.
c) Calculate and display the total and average marks.
d) Determine whether the student has passed or failed. A student must score at least 40
marks in each subject to pass.
e) Assign a grade based on the average marks:
Average ≥ 90 – Grade A
Average ≥ 75 – Grade B,
Average ≥ 60 – Grade C,
Average ≥ 40 – Grade D,
otherwise Grade F.
f) Display the student details, total, average, result and grade in a properly formatted
manner.
'''

import sys
if len(sys.argv) != 6:
    print("Usage: python result.py NAME REGISTER MARK1 MARK2 MARK3")
else:
    name = sys.argv[1]
    register_number = sys.argv[2]
    mark1 = float(sys.argv[3])
    mark2 = float(sys.argv[4])
    mark3 = float(sys.argv[5])
    total = mark1 + mark2 + mark3
    average = total / 3
    if mark1 >= 40 and mark2 >= 40 and mark3 >= 40:
            result = "Pass"
    else:
            result = "Fail"
    if average >= 90:
            grade = "A"
    elif average >= 75:
            grade = "B"
    elif average >= 60:
            grade = "C"
    elif average >= 40:
            grade = "D"
    else:
            grade = "F"
    print("Student name:", name)
    print("Register number:", register_number)
    print("Marks:", mark1, mark2, mark3)
    print("Total:", total)
    print("Average:", average)
    print("Result:", result)
    print("Grade:", grade)
