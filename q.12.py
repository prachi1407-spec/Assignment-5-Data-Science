import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

student_data = pd.DataFrame({
    "Name": ["Prachi", "Riya", "Aman", "Neha", "Karan"],
    "Marks": [88, 92, 75, 85, 95]
})

sns.barplot(x="Name", y="Marks", data=student_data)

plt.title("Student Marks Analysis")

plt.show()