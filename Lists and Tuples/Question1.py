'''
Write a Python program to generate a list containing numbers between 1 and 20 that are divisible
by 2 or 3. Perform the following operations on the generated list:
a) Display the complete list.
b) Display the first and last elements.
c) Display the first three elements.
d) Ask the user to enter a number and check whether it is present in the list.
e) Ask the user to enter a number and display its position if it is present.
f) Add the number 18 to the list.
g) Insert the number 12 at the second position.
h) Find how many times 12 occurs in the list.
i) Remove one occurrence of 12 from the list.
j) Remove the last element and display the removed element.
k) Reverse the list.
l) Arrange the elements in ascending order.
m) Display the elements in descending order.
n) Find and display the smallest value.
o) Find and display the largest value.
p) Calculate and display the total of all the elements.
q) Calculate and display the average of the elements.
r) Display the total number of elements in the list.
'''

numbers = []
for number in range(1, 21):
    if number % 2 == 0 or number % 3 == 0:
            numbers.append(number)
print("List:", numbers)
print("First and last:", numbers[0], numbers[-1])
print("First three:", numbers[:3])
check_value = int(input("Number to check: "))
print("Present:", check_value in numbers)
position_value = int(input("Number whose position is needed: "))
if position_value in numbers:
    print("Position (1-based):", numbers.index(position_value) + 1)
else:
    print("Number is not present")
numbers.append(18)
numbers.insert(1, 12)
print("Count of 12:", numbers.count(12))
numbers.remove(12)
removed = numbers.pop()
print("Removed last element:", removed)
numbers.reverse()
print("Reversed:", numbers)
numbers.sort()
print("Ascending:", numbers)
print("Descending:", sorted(numbers, reverse=True))
print("Smallest:", min(numbers))
print("Largest:", max(numbers))
print("Total:", sum(numbers))
print("Average:", sum(numbers) / len(numbers))
print("Number of elements:", len(numbers))
