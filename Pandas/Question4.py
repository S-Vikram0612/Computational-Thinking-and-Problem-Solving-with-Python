'''
Using the supplied data, calculate average, median, maximum, minimum, and total electricity
units; calculate average and total bill amount.
'''

import pandas as pd
data = {
    "Consumer_ID": [101, 102, 103, 104, 105, 106, 106, 107],
    "Consumer_Name": ["Arun", "Priya", "Kumar", "Divya",
                                        "Rahul", "Meena", "Meena", "Suresh"],
    "Area": ["Adyar", "Velachery", "Tambaram", "Adyar",
                    "Velachery", "Tambaram", "Tambaram", "Adyar"],
    "Units_Consumed": [250, None, 180, 320, None, 210, 210, 280],
    "Bill_Amount": [1250, 900, None, 1600, 1100, None, None, 1400],
    "Billing_Month": ["January", "January", "January", "January",
                                        "February", "February", "February", "February"]
}
df = pd.DataFrame(data)
print("Average units:", df["Units_Consumed"].mean())
print("Median units:", df["Units_Consumed"].median())
print("Maximum units:", df["Units_Consumed"].max())
print("Minimum units:", df["Units_Consumed"].min())
print("Total units:", df["Units_Consumed"].sum())
print("Average bill:", df["Bill_Amount"].mean())
print("Total bill:", df["Bill_Amount"].sum())
