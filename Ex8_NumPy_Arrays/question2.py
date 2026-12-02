'''
A fitness centre records the calories burned by five members during four different workout
sessions. The management wants to compare workout performance and identify members who
consistently perform well.
calories = np.array([ [250, 300, 280, 350], [180, 220, 200, 240], [400, 380, 420, 450], [150, 170,
160, 190], [320, 340, 310, 360] ])
a) Display the dimensions, shape, size and data type of the recorded data.
b) Extract the calorie values of the third member across all workout sessions and the values
recorded during the first two sessions for all members.
c) Calculate the total calories burned by each member.
d) Identify the member who burned the maximum total calories and the member who burned the
minimum total calories.
e) Calculate the total calories burned by all members during each workout session and identify
the session with the highest total.
f) Display the complete workout records of members whose total calorie expenditure exceeded
1200.
g) Identify the workout session in which the highest individual calorie expenditure was recorded,
along with the corresponding member index.
'''

import numpy as np
calories = np.array([
    [250, 300, 280, 350],
    [180, 220, 200, 240],
    [400, 380, 420, 450],
    [150, 170, 160, 190],



    [320, 340, 310, 360]
])
member_totals = calories.sum(axis=1)
session_totals = calories.sum(axis=0)
print("Dimensions:", calories.ndim)
print("Shape:", calories.shape)
print("Size:", calories.size)
print("Data type:", calories.dtype)
print("Third member:", calories[2, :])
print("First two sessions for all members:")
print(calories[:, :2])
print("Total calories by member:", member_totals)
print("Member with maximum total (index):", member_totals.argmax())
print("Member with minimum total (index):", member_totals.argmin())
print("Session totals:", session_totals)
print("Session with highest total (index):", session_totals.argmax())
print("Records for members over 1200:")
print(calories[member_totals > 1200])
highest_index = np.argmax(calories)
member_index = highest_index // calories.shape[1]
session_index = highest_index % calories.shape[1]
print("Highest individual reading:", calories.max())
print("Member index:", member_index)
print("Workout session index:", session_index)
