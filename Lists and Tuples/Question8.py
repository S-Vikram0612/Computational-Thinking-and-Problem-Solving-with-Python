'''
An online shopping application stores the details of a product in a tuple. The product information
includes the product name, category, price, and rating. Write a Python program to create the
following tuple:
product = ("Wireless Mouse", "Electronics", 799, 4.5) Perform the following operations:
a) Display the product name and price using tuple indexing.
b) Display the category and rating using tuple slicing.
c) Ask the user to enter a value and check whether it is present in the tuple.
d) Display the number of elements in the tuple.
e) Unpack the tuple into separate variables and display the product details as a meaningful
sentence.
f) Create another tuple containing the discount percentage and stock availability, and concatenate
it with the product tuple to create a new tuple.
'''

product = ("Wireless Mouse", "Electronics", 799, 4.5)
print("Name:", product[0])
print("Price:", product[2])
print("Category and rating:", product[1:4:2])
value = input("Value to search in tuple: ")
print("Present:", value in product)
print("Number of elements:", len(product))
name, category, price, rating = product
print(f"{name} is in {category}, costs ₹{price}, and has a rating of {rating}.")
additional_details = (10, True)
combined_product = product + additional_details



print("Combined tuple:", combined_product)
