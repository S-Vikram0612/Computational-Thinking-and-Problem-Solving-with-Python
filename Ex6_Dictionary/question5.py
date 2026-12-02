'''
Two supermarket branches record the quantities of products sold:
branch1={"Rice":20,"Sugar":15,"Oil":10}
branch2 = {"Rice": 12, "Sugar": 8, "Wheat": 18}
a) Combine both dictionaries into one.
b) If a product appears in both dictionaries, add its quantities.
c) Display the final product-wise quantities.
'''

branch1 = {"Rice": 20, "Sugar": 15, "Oil": 10}
branch2 = {"Rice": 12, "Sugar": 8, "Wheat": 18}
combined = branch1.copy()
for product, quantity in branch2.items():
    combined[product] = combined.get(product, 0) + quantity
print("Product quantities:", combined)
