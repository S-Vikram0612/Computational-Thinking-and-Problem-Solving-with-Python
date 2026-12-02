'''
Ask the user to enter marks scored in four subjects. Compute the total and percentage, then
display a grade based on the following criteria:
percentage ≥ 90 -- Grade A
80 ≤ percentage < 90 -- Grade B
70 ≤ percentage < 80 -- Grade C
60 ≤ percentage < 70 -- Grade D
percentage < 60 – Fail
'''

marks = []
for subject in range(1, 5):
    marks.append(float(input(f"Enter mark for subject {subject}: ")))
total = sum(marks)
percentage = total / 4
if percentage >= 90:
    grade = "A"
elif percentage >= 80:
    grade = "B"
elif percentage >= 70:
    grade = "C"
elif percentage >= 60:
    grade = "D"
else:
    grade = "Fail"
print("Total =", total)
print("Percentage =", percentage)
print("Grade =", grade)
