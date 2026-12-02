'''
A bookstore maintains the following dictionary: books = {"Python": 450, "Java": 500, "C": 300}
a) Add C++ with a price of ₹400.
b) Update the price of Python to ₹480.
c) Remove C using pop().
d) Display the number of books and check whether Java is present.
e) Use update() to add SQL priced at ₹350.
f) Create a copy of the dictionary, clear the copied dictionary, and display it.
'''

books = {"Python": 450, "Java": 500, "C": 300}
books["C++"] = 400
books["Python"] = 480
books.pop("C")
print("Number of books:", len(books))
print("Java is present:", "Java" in books)
books.update({"SQL": 350})
print("Updated books:", books)
books_copy = books.copy()
books_copy.clear()
print("Cleared copy:", books_copy)
