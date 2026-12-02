'''
A class has five students. The marks obtained by each student in three subjects are stored as a
nested list, where each inner list represents the marks of one student. marks = [ [78, 85, 91], [62,
74, 69], [88, 92, 95], [45, 67, 58], [90, 81, 87] ]
Write a Python program to display the marks of each student, calculate and display the total
marks obtained by each student, and calculate and display the average marks obtained by each
student.
'''

marks = [
    [78, 85, 91],
    [62, 74, 69],
    [88, 92, 95],
    [45, 67, 58],
    [90, 81, 87]
]
for student_number, student_marks in enumerate(marks, start=1):
    total = 0
    for mark in student_marks:
            total += mark
    average = total / len(student_marks)
    print("Student", student_number, "marks:", student_marks)
    print("Total:", total, "Average:", average)
