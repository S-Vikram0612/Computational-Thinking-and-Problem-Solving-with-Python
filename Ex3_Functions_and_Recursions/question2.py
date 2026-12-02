'''
Write a function calculate_bill(units, rate=8) to calculate an electricity bill. The function should
compute the energy cost as units × rate. If the units consumed exceed 300, add an additional 10%
surcharge on the energy cost (10% of units × rate). Then add a fixed meter maintenance cha rge of
₹50 to get the final bill amount and return it. Call the function twice: using only the units (default
rate of ₹8 applied) and using units and a different rate, with units above 300
'''

def calculate_bill(units, rate=8):
    energy_cost = units * rate
    surcharge = energy_cost * 0.10 if units > 300 else 0
    return energy_cost + surcharge + 50

print("Default rate bill:", calculate_bill(float(input("Units (default-rate example): "))))
print("Custom rate bill:", calculate_bill(float(input("Units (>300): ")), float(input("Rate: "))))
