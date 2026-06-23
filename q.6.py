import pandas as pd
import numpy as np

student_data = {
    "Name": ["Prachi", "Riya", "Aman", "Neha", "Karan"],
    "Marks": [88, np.nan, 92, 75, np.nan],
    "City": ["Pilani", "Jaipur", np.nan, "Pune", "Delhi"]
}

df = pd.DataFrame(student_data)

print("Original Data:")
print(df)

print("\nMissing Values:")
print(df.isnull())

df["Marks"] = df["Marks"].fillna(df["Marks"].mean())

print("\nAfter Filling Missing Marks:")
print(df)

df = df.dropna()

print("\nAfter Removing Remaining Missing Values:")
print(df)