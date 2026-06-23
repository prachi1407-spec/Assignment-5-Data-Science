import pandas as pd

student_data = {
    "Name": ["Prachi", "Riya", "Aman", "Neha", "Karan",
             "Rohit", "Pooja", "Arjun", "Rahul", "Simran"],
    "Age": [19, 20, 18, 21, 19, 20, 18, 22, 19, 20],
    "Marks": [88, 75, 92, 68, 81, 95, 77, 84, 71, 89],
    "City": ["Pilani", "Jaipur", "Delhi", "Pune", "Mumbai",
             "Pilani", "Jaipur", "Delhi", "Pune", "Mumbai"]
}

df = pd.DataFrame(student_data)

print("First 5 Records:")
print(df.head())

print("\nSummary Statistics:")
print(df.describe())

print("\nStudents with Marks Greater Than 75:")
print(df[df["Marks"] > 75])

print("\nStudents Sorted by Marks:")
print(df.sort_values(by="Marks", ascending=False))