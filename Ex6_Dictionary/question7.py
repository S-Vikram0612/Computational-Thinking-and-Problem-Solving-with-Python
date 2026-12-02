'''
Consider the following dictionary:
products = {"Laptop": 55000, "Mouse": 700, "Keyboard": 1500, "Monitor": 12000, "Webcam":
2500}
a) Sort the dictionary by product name in ascending order.
b) Sort it by product name in descending order.
c) Sort it by price in ascending order.
d) Sort it by price in descending order.
e) Display the most expensive and least expensive products.
'''

products = {
    "Laptop": 55000, "Mouse": 700, "Keyboard": 1500,
    "Monitor": 12000, "Webcam": 2500
}
print("Name ascending:", sorted(products.items()))
print("Name descending:", sorted(products.items(), reverse=True))
print("Price ascending:", sorted(products.items(), key=lambda item: item[1]))
print("Price descending:", sorted(products.items(), key=lambda item: item[1], reverse=True))
print("Most expensive:", max(products, key=products.get), max(products.values()))
print("Least expensive:", min(products, key=products.get), min(products.values()))
