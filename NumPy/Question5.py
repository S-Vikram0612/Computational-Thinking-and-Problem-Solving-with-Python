'''
An electricity board monitors the daily electricity consumption of five households over four
consecutive days. The department wants to analyse consumption patterns, identify high
consumption households and prepare data for energy conservation initiatives.
consumption = np.array([ [12, 15, 14, 18], [20, 22, 19, 25], [8, 10, 9, 11], [25, 28, 30, 27], [15,
17, 16, 19] ])
a) Display the dimensions, shape, size and data type of the consumption array.
b) Extract the consumption records of the fourth household and the readings recorded on the first
two days for all households.
c) Add the consumption records of a new household [18, 20, 22, 24] to the existing dataset.
d) Insert a new day's readings [16, 24, 12, 32, 20] into the updated dataset.
e) Remove the records of the third household from the original dataset and display the resulting
array.
f) Identify the households whose consumption on any day was greater than 25 units.
g) Identify the household indices that have at least one consumption reading matching any of the
values [10, 20, 30].
'''

import numpy as np
consumption = np.array([
    [12, 15, 14, 18],
    [20, 22, 19, 25],
    [8, 10, 9, 11],
    [25, 28, 30, 27],
    [15, 17, 16, 19]
])
print("Dimensions:", consumption.ndim)
print("Shape:", consumption.shape)
print("Size:", consumption.size)
print("Data type:", consumption.dtype)
print("Fourth household:", consumption[3, :])
print("First two days:")
print(consumption[:, :2])
new_household = [18, 20, 22, 24]
updated = np.zeros((6, 4), dtype=int)
for row in range(5):
    for column in range(4):
            updated[row][column] = consumption[row][column]
for column in range(4):
    updated[5][column] = new_household[column]
print("After adding the new household:")
print(updated)
# The question gives five new-day readings for six households.
# 22 is assumed for the new household's sixth reading.
new_day = [16, 24, 12, 32, 20, 22]
updated_with_day = np.zeros((6, 5), dtype=int)
for row in range(6):
    for column in range(4):
            updated_with_day[row][column] = updated[row][column]
    updated_with_day[row][4] = new_day[row]
print("After inserting the new day:")
print(updated_with_day)
without_third_household = np.zeros((4, 4), dtype=int)
new_row = 0
for row in range(5):
    if row != 2:
            for column in range(4):
                    without_third_household[new_row][column] = consumption[row][column]
            new_row = new_row + 1
print("Original data without household 3:")
print(without_third_household)
high_households = []
for row in range(5):
    found_high_value = False
    for column in range(4):
            if consumption[row][column] > 25:
                    found_high_value = True
    if found_high_value:
            high_households.append(row)
print("Household indices with a reading above 25:", high_households)
matching_households = []
for row in range(5):
    found_match = False
    for column in range(4):
            value = consumption[row][column]
            if value == 10 or value == 20 or value == 30:
                    found_match = True
    if found_match:
            matching_households.append(row)
print("Household indices matching 10, 20, or 30:", matching_households)
