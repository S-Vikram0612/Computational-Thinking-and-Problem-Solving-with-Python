'''
Using the supplied DataFrame, display missing cells and per-column counts; fill missing units
with the units mean, forward-fill missing bills, and remove duplicate rows.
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
print("Missing-value locations:")
print(df.isnull())
print("Missing-value count by column:")
print(df.isnull().sum())
average_units = df["Units_Consumed"].mean()
df["Units_Consumed"] = df["Units_Consumed"].fillna(average_units)
df["Bill_Amount"] = df["Bill_Amount"].ffill()
df = df.drop_duplicates()
print("Cleaned DataFrame:")
print(df)
