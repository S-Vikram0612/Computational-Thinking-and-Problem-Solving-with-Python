'''
Create the supplied electricity DataFrame. Display its columns, dimensions, first five and last
three rows, data types, descriptive statistics, selected columns, and consumers with more than 200
units.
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
print("DataFrame:")
print(df)
print("Column names:", df.columns)
print("Dimensions:", df.ndim)
print("Rows and columns:", df.shape)
print("First five rows:")
print(df.head())
print("Last three rows:")
print(df.tail(3))
print("Data types:")
print(df.dtypes)
print("Descriptive statistics:")
print(df.describe())
print("Name, area, and units:")
print(df[["Consumer_Name", "Area", "Units_Consumed"]])
print("Consumers using more than 200 units:")
print(df[df["Units_Consumed"] > 200])
