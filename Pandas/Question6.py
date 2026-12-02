'''
Group the supplied consumer records by area. Display average units by area, total units by billing
month, record counts by area, and grouped average/max units and total bill.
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
print("Average units by area:")
print(df.groupby("Area")["Units_Consumed"].mean())
print("Total units by billing month:")
print(df.groupby("Billing_Month")["Units_Consumed"].sum())
print("Number of records by area:")
print(df.groupby("Area").size())
print("Area summary:")
summary = df.groupby("Area").agg({
    "Units_Consumed": ["mean", "max"],
    "Bill_Amount": "sum"
})
print(summary)
