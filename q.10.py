import matplotlib.pyplot as plt

subjects = ["Python", "Java", "C++", "SQL"]
marks = [85, 78, 90, 82]

plt.bar(subjects, marks)

plt.title("Marks in Different Subjects")
plt.xlabel("Subjects")
plt.ylabel("Marks")

plt.show()