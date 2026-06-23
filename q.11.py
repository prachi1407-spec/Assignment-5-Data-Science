import matplotlib.pyplot as plt

expenses = [3000, 2000, 1500, 3500]
categories = ["Food", "Travel", "Shopping", "Rent"]

plt.pie(expenses, labels=categories, autopct="%1.1f%%")

plt.title("Monthly Expenses Distribution")

plt.show()