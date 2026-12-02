'''
Using the supplied DataFrame, update consumer 103 to 200 units; add Revised_Bill with a 5%
charge; add consumer 108; change consumer 104's month to February; delete Consumer_ID.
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
df.loc[df["Consumer_ID"] == 103, "Units_Consumed"] = 200
df["Revised_Bill"] = df["Bill_Amount"] * 1.05
df.loc[len(df)] = [
    108, "Lakshmi", "Velachery", 300, 1500, "February", 1575
]
df.loc[df["Consumer_ID"] == 104, "Billing_Month"] = "February"
df = df.drop(columns=["Consumer_ID"])
print(df)
