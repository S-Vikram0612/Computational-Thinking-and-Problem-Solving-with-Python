'''
4. Travel Expense Tracker A group of students participating in a technical symposium in
another city records their daily expenses during the trip. The expenses include food,
transport, accommodation and shopping.
Develop a Python program to organise and analyse the expenses. Consider the following
expense records:
expenses = [ ("Food", 450), ("Transport", 300), ("Accommodation", 1500), ("Shopping",
800), ("Food", 250), ("Transport", 200), ("Food", 350) ]
a) Display all expense records and calculate the total expenditure during the trip.
b) Create a dictionary to store the total expenditure under each expense category,
accumulating amounts when a category occurs more than once.
c) Display the category-wise expenditure and identify the category with the highest
expenditure.
d) Accept an expense category from the user and display the total amount spent under that
category.
e) Write the expense records and category-wise expenditure summary into
travel_expenses.txt. Read the file and display the stored details.
'''

expenses = [("Food", 450), ("Transport", 300), ("Accommodation", 1500), ("Shopping", 800), ("Food", 250), ("Transport", 200), ("Food", 350)]
for item in expenses: print(item)
print("Total expenditure:", sum(amount for category, amount in expenses))
summary = {}
for category, amount in expenses: summary[category] = summary.get(category, 0) + amount
for category, amount in summary.items(): print(category, amount)
print("Highest category:", max(summary, key=summary.get))
category = input("Category to search: ").strip().title()
print("Amount:", summary.get(category, 0))
with open("travel_expenses.txt", "w", encoding="utf-8") as f:
    f.write("Records:\n")
    for item in expenses: f.write(f"{item}\n")
    f.write("Summary:\n")
    for cat, amount in summary.items(): f.write(f"{cat}: ₹{amount}\n")
with open("travel_expenses.txt", encoding="utf-8") as f: print(f.read())
