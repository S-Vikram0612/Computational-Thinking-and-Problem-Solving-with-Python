'''
Write a function statistics(*numbers) that accepts a variable number of numerical values and
returns the total, average, maximum, and minimum, calculating each using a loop over the
arguments directly (do not store intermediate values in a separate list).
'''

def statistics(*numbers):
    if not numbers: raise ValueError("Provide at least one number")
    total = 0
    maximum = minimum = numbers[0]
    for value in numbers:
        total += value
        if value > maximum: maximum = value
        if value < minimum: minimum = value
    return total, total / len(numbers), maximum, minimum

print(statistics(10, 20, 5, 15))
