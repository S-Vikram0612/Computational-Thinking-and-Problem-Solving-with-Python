'''
Write a Python program using a while loop that repeatedly asks the user to enter a number. For
each number entered, the program should update running counts of: how many numbers were
even, how many were odd, how many were positive, and how many were negative. The user
should be able to type “exit” at any point instead of a number to stop entering values, after which
the program should display all four counts along with the total number of values entered.
'''

even_count = odd_count = positive_count = negative_count = total_count = 0
while True:
    entry = input("Enter a number or type exit: ").strip()
    if entry.lower() == "exit":
            break
    number = int(entry)
    total_count += 1
    if number % 2 == 0:
            even_count += 1
    else:
            odd_count += 1
    if number > 0:
            positive_count += 1
    elif number < 0:
            negative_count += 1
print("Even numbers =", even_count)
print("Odd numbers =", odd_count)
print("Positive numbers =", positive_count)
print("Negative numbers =", negative_count)
print("Total values =", total_count)
