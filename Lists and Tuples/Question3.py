'''
Write a Python program to read 10 integers from the user and store them in a list. Write separate
user defined functions to display the list, find the smallest element, find the largest element, and
search for an element. Ask the user to enter an element to search for and display its position if it
is present in the list; otherwise, display an appropriate message. Do not use built-in functions
'''

def display_values(values):
    print("List:", values)
def find_smallest(values):
    smallest = values[0]
    for value in values:
            if value < smallest:
                    smallest = value
    return smallest
def find_largest(values):
    largest = values[0]
    for value in values:
            if value > largest:
                    largest = value
    return largest
def search_value(values, target):
    position = 0
    for value in values:
            if value == target:
                    return position
            position += 1
    return -1
numbers = []
for i in range(10):
    numbers.append(int(input(f"Enter integer {i + 1}: ")))
display_values(numbers)
print("Smallest:", find_smallest(numbers))
print("Largest:", find_largest(numbers))
target = int(input("Value to search: "))
position = search_value(numbers, target)
if position >= 0:
    print("Found at position", position + 1)
else:
    print("Value not found")
