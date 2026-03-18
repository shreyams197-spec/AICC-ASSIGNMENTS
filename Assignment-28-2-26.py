import pandas as pd
import matplotlib.pyplot as plt

# Sample data
data = {
    "Student": ["A", "B", "C", "D", "E"],
    "Maths": [85, 90, 78, 92, 88],
    "Science": [80, 85, 75, 95, 89],
    "English": [78, 82, 74, 88, 90]
}

df = pd.DataFrame(data)

average_marks = df[["Maths", "Science", "English"]].mean()

plt.bar(average_marks.index, average_marks.values)
plt.title("Average Marks per Subject")
plt.xlabel("Subjects")
plt.ylabel("Average Marks")
plt.show()

student_d = df.loc[3, ["Maths", "Science", "English"]]

plt.pie(student_d, labels=student_d.index, autopct="%1.1f%%")
plt.title("Student D Marks Distribution")
plt.show()

plt.hist(df["Maths"], bins=5)
plt.title("Distribution of Maths Marks")
plt.xlabel("Marks")
plt.ylabel("Number of Students")
plt.show()