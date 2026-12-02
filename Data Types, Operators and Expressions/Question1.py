'''
Priya wants to deposit ₹75,000 in a bank's fixed deposit scheme that offers a simple annual
interest rate (R) of 7.5% for a period (T) of 3 years. Compute the Simple Interest (SI) she will
earn at the end of 3 years and calculate the Maturity Amount (MA) she will receive.
a. Identify the inputs required to solve the problem.
b. Devise a solution and represent the same using flowchart.
c. Develop a program to compute the simple interest and the maturity amount for the given
deposit.
'''

principal = float(input("Enter principal amount : "))
rate = float(input("Enter rate : "))
time = float(input("Enter time period : "))
simple_interest = (principal * rate * time) / 100
maturity_amount = principal + simple_interest
print("Simple Interest =", simple_interest)
print("Maturity Amount =", maturity_amount)
