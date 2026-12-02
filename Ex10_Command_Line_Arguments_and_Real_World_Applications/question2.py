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
if len(sys.argv) != 5: raise SystemExit("Usage: script.py CUSTOMER PRODUCT UNIT_PRICE QUANTITY")
customer, product = sys.argv[1:3]
price, quantity = float(sys.argv[3]), int(sys.argv[4])
purchase = price * quantity
rate = 0.15 if purchase >= 10000 else 0.10 if purchase >= 5000 else 0.05 if purchase >= 2000 else 0
discount = purchase * rate
print(f"Customer: {customer}\nProduct: {product}\nUnit price: ₹{price:.2f}\nQuantity: {quantity}\nPurchase amount: ₹{purchase:.2f}\nDiscount: ₹{discount:.2f}\nFinal bill: ₹{purchase-discount:.2f}")
