'''
An e-commerce company monitors the quantities of six products sold during a promotional
campaign. The sales department wants to identify popular products, compare sales performance
and determine which products need promotional attention.
sales = np.array([120, 85, 150, 60, 120, 200])
a) Display the sales data along with its dimensions, shape and size.
b) Display the sales quantities of the first three and last two products.
c) Calculate the total quantity of products sold and the difference between the highest and lowest
sales quantities.
d) Arrange the sales quantities in ascending and descending order.
e) Identify the unique sales quantities and determine the indices of products arranged in
ascending order of sales.
f) Display the sales quantities of products that sold more than 100 units.
g) Identify the indices of products whose sales were below 100 units and identify the products
with the highest and lowest sales.
'''

import numpy as np
sales = np.array([120, 85, 150, 60, 120, 200])
print("Sales:", sales)
print("Dimensions:", sales.ndim)
print("Shape:", sales.shape)
print("Size:", sales.size)
print("First three:", sales[:3])
print("Last two:", sales[-2:])
print("Total sold:", sales.sum())



print("Difference between highest and lowest:", sales.max() - sales.min())
print("Ascending:", np.sort(sales))
print("Descending:", np.sort(sales)[::-1])
print("Unique quantities:", np.unique(sales))
print("Indices in ascending order:", np.argsort(sales))
print("Sales above 100:", sales[sales > 100])
print("Indices below 100:", np.where(sales < 100)[0])
print("Index of highest sales:", sales.argmax())
print("Index of lowest sales:", sales.argmin())
