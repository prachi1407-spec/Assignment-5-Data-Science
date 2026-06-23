import pandas as pd

students = pd.DataFrame({
    "StudentID": [1, 2, 3, 4],
    "Name": ["Prachi", "Riya", "Aman", "Neha"],
    "Department": ["CSE", "IT", "ECE", "CSE"]
})

results = pd.DataFrame({
    "StudentID": [1, 2, 3, 4],
    "Marks": [88, 92, 75, 85],
    "Grade": ["A", "A", "B", "A"]
})

merged_data = pd.merge(students, results, on="StudentID")

print("Merged Data:")
print(merged_data)

print("\nStudents with Grade A:")
print(merged_data[merged_data["Grade"] == "A"])