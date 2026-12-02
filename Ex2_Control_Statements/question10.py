'''
Write a Python program using a while loop that repeatedly asks the user to enter a number. For
each number entered, the program should update running counts of: how many numbers were
even, how many were odd, how many were positive, and how many were negative. The user
should be able to type “exit” at any point instead of a number to stop entering values, after which
the program should display all four counts along with the total number of values entered.
'''

even = odd = positive = negative = total = 0
while True:
    entry = input("Enter a number or 'exit': ").strip()
    if entry.lower() == "exit":
        break
    try:
        value = int(entry)
    except ValueError:
        print("Please enter an integer or 'exit'.")
        continue
    total += 1
    if value % 2 == 0: even += 1
    else: odd += 1
    if value > 0: positive += 1
    elif value < 0: negative += 1
print("Even:", even, "Odd:", odd, "Positive:", positive, "Negative:", negative, "Total:", total)
