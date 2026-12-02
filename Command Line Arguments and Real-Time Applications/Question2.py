'''
2. Shopping Bill Calculation An online shopping application accepts customer and product
details through command-line arguments. The application calculates the total purchase
amount and applies a discount based on the purchase value.
Write a Python program to perform the following operations:
a) Accept the customer name, product name, unit price and quantity through command-
line arguments.
b) Display the customer name, product name, unit price and quantity.
c) Calculate the total purchase amount.
d) Apply a discount based on the following conditions:
Purchase amount ≥ ₹10,000 – 15% discount;
Purchase amount ≥ ₹5,000 – 10% discount;
Purchase amount ≥ ₹2,000 – 5% discount;
otherwise, no discount.
e) Calculate the final bill amount after applying the discount.
f) Display the customer details, purchase amount, discount amount and final bill amount.
'''

import sys
if len(sys.argv) != 5:
    print("Usage: python bill.py CUSTOMER PRODUCT UNIT_PRICE QUANTITY")
else:
    customer = sys.argv[1]
    product = sys.argv[2]
    unit_price = float(sys.argv[3])
    quantity = int(sys.argv[4])
    purchase_amount = unit_price * quantity
    if purchase_amount >= 10000:
            discount_rate = 0.15
    elif purchase_amount >= 5000:
            discount_rate = 0.10
    elif purchase_amount >= 2000:
            discount_rate = 0.05
    else:
            discount_rate = 0
    discount_amount = purchase_amount * discount_rate
    final_amount = purchase_amount - discount_amount
    print("Customer:", customer)
    print("Product:", product)
    print("Unit price:", unit_price)
    print("Quantity:", quantity)
    print("Purchase amount:", purchase_amount)
    print("Discount amount:", discount_amount)
    print("Final bill:", final_amount)
