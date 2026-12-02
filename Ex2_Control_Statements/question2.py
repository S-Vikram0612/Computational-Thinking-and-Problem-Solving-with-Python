'''
A firm awards a festival bonus to its staff. Male employees receive a 6% bonus on their salary,
while female employees receive a 12% bonus. Additionally, if an employee's salary is below Rs.
12,000/-, they receive an extra 3% bonus. Write a program that computes the bonus amount and
prints the final salary after the bonus is added.
'''

gender = input("Enter gender (M/F): ").strip().upper()
salary = float(input("Enter salary: "))
if gender == "M":
    rate = 0.06
elif gender == "F":
    rate = 0.12
else:
    raise ValueError("Enter M or F")
if salary < 12000:
    rate += 0.03
bonus = salary * rate
print("Bonus amount =", bonus)
print("Final salary =", salary + bonus)
