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
if len(sys.argv) != 6: raise SystemExit("Usage: script.py NAME REGISTER MARK1 MARK2 MARK3")
name, register = sys.argv[1:3]
marks = [float(x) for x in sys.argv[3:6]]
total = sum(marks); average = total / 3
result = "Pass" if all(m >= 40 for m in marks) else "Fail"
grade = "A" if average >= 90 else "B" if average >= 75 else "C" if average >= 60 else "D" if average >= 40 else "F"
print(f"Student: {name}\nRegister: {register}\nMarks: {marks}\nTotal: {total:.2f}\nAverage: {average:.2f}\nResult: {result}\nGrade: {grade}")
