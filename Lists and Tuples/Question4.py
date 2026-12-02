'''
a) A data analyst wants to generate different groups of numbers from a given range. Write a
Python program using list comprehension to create the following lists:
• A list containing numbers from 1 to 50.
• A list containing only the even numbers from 1 to 50.
b) An online store maintains the prices of products in a list. Write a Python program using list
comprehension to perform the following tasks. prices = [250, 799, 1200, 450, 999, 1500, 350,
2000] • Create a list containing only products priced above ₹1000. • Create a list containing
prices after applying a 10% discount.
'''

numbers = [number for number in range(1, 51)]
even_numbers = [number for number in numbers if number % 2 == 0]
prices = [250, 799, 1200, 450, 999, 1500, 350, 2000]
above_1000 = [price for price in prices if price > 1000]
discounted_prices = [price * 0.90 for price in prices]
print("Numbers 1-50:", numbers)
print("Even numbers:", even_numbers)
print("Prices above ₹1000:", above_1000)
print("Prices after 10% discount:", discounted_prices)
