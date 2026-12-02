'''
Pandas Series – Daily Rainfall Monitoring A weather monitoring centre records the rainfall (in
mm) across seven consecutive days in a particular location.
Create a Pandas Series using the following data.
import pandas as pd
rainfall = pd.Series( [12, 0, 25, 8, 45, 0, 18], index=['Monday', 'Tuesday', 'Wednesday',
'Thursday', 'Friday', 'Saturday', 'Sunday'] )
1) Series creation and operations
a) Create a Pandas Series using the given rainfall data and display the Series.
b) Display the values and index labels of the Series separately.
c) Retrieve the rainfall recorded on Wednesday using its index label.
d) Retrieve the rainfall recorded from Tuesday to Friday using slicing.
e) Display the days on which rainfall was greater than 15 mm using Boolean indexing.
f) Calculate the total rainfall recorded during the week.
g) Calculate the average, maximum and minimum rainfall using appropriate Series methods.
h) Add 5 mm to the rainfall recorded on each day and display the updated Series.
i) Identify the days on which no rainfall was recorded.
j) Add a new entry named Monday (Next Week) with 30 mm rainfall.
k) Delete the rainfall record for Saturday.
l) Sort the Series based on rainfall values in descending order.
m) Sort the Series based on the day labels in alphabetical order.
'''

import pandas as pd
rainfall = pd.Series(
    [12, 0, 25, 8, 45, 0, 18],
    index=["Monday", "Tuesday", "Wednesday", "Thursday",
                    "Friday", "Saturday", "Sunday"]
)
print("Rainfall series:")
print(rainfall)
print("Values:", rainfall.values)
print("Index labels:", rainfall.index)
print("Wednesday rainfall:", rainfall["Wednesday"])
print("Tuesday to Friday:")
print(rainfall.loc["Tuesday":"Friday"])
print("Days with more than 15 mm:")
print(rainfall[rainfall > 15])
print("Total:", rainfall.sum())
print("Average:", rainfall.mean())
print("Maximum:", rainfall.max())
print("Minimum:", rainfall.min())
print("Rainfall after adding 5 mm:")
print(rainfall + 5)
print("Days with no rainfall:")
print(rainfall[rainfall == 0].index)
rainfall["Monday (Next Week)"] = 30
rainfall = rainfall.drop("Saturday")
print("Sorted by rainfall, descending:")
print(rainfall.sort_values(ascending=False))
print("Sorted by day label:")
print(rainfall.sort_index())
