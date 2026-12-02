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

expenses = [
    ("Food", 450),
    ("Transport", 300),
    ("Accommodation", 1500),
    ("Shopping", 800),
    ("Food", 250),
    ("Transport", 200),
    ("Food", 350)
]
category_totals = {}
total_spent = 0
for category, amount in expenses:
    total_spent = total_spent + amount
    if category in category_totals:
            category_totals[category] = category_totals[category] + amount
    else:
            category_totals[category] = amount
print("Expense records:")
for record in expenses:
    print(record)
print("Total expenditure:", total_spent)
print("Category totals:", category_totals)
highest_category = ""
highest_amount = -1
for category in category_totals:
    if category_totals[category] > highest_amount:
            highest_category = category
            highest_amount = category_totals[category]
print("Highest category:", highest_category, highest_amount)
search_category = input("Enter category to find: ").strip().title()
if search_category in category_totals:
    print(search_category, category_totals[search_category])
else:
    print("Category not found")
fh = open("travel_expenses.txt", "w")
fh.write("Expense records:\n")
for record in expenses:
    fh.write(str(record) + "\n")
fh.write("Category totals: " + str(category_totals) + "\n")
fh.close()
fh = open("travel_expenses.txt", "r")
print(fh.read())
fh.close()
