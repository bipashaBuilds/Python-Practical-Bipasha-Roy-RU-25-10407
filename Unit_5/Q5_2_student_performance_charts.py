# Name: Bipasha Roy
# Roll Number: RU-25-10407
# Unit: 5
# Question Number: 5.2

import pandas as pd
import matplotlib.pyplot as plt

names = [
    "Aarav", "Meera", "Rohan", "Anaya", "Kabir",
    "Diya", "Ishaan", "Sana", "Vivaan", "Tara",
    "Arjun", "Kiara", "Dev", "Myra", "Aditya",
    "Nisha", "Reyansh", "Ira", "Ayaan", "Avni"
]

data = {
    "Name": names,
    "Python": [85, 92, 70, 76, 65, 88, 72, 95, 60, 81, 78, 89, 67, 91, 74, 83, 69, 94, 80, 86],
    "Maths": [78, 88, 66, 82, 70, 91, 75, 87, 64, 79, 84, 90, 72, 86, 68, 80, 77, 93, 71, 85],
    "DBMS": [82, 90, 74, 80, 69, 86, 78, 92, 63, 84, 76, 88, 70, 89, 73, 81, 67, 95, 79, 87],
    "OS": [75, 85, 72, 78, 66, 89, 80, 90, 62, 83, 77, 86, 71, 92, 69, 82, 74, 91, 76, 88],
    "AI_ML": [90, 94, 75, 84, 72, 93, 81, 96, 68, 85, 79, 91, 73, 89, 76, 87, 70, 95, 82, 90]
}

df = pd.DataFrame(data)
subjects = ["Python", "Maths", "DBMS", "OS", "AI_ML"]

df["Total"] = df[subjects].sum(axis=1)
df["Percentage"] = df["Total"] / len(subjects)

def get_grade(percentage):
    if percentage >= 90:
        return "A"
    elif percentage >= 80:
        return "B"
    elif percentage >= 70:
        return "C"
    elif percentage >= 60:
        return "D"
    else:
        return "F"

df["Grade"] = df["Percentage"].apply(get_grade)

print("--- STUDENT PERFORMANCE ---")
print(df)
print("\nSubject averages:")
print(df[subjects].mean())

# Chart 1: Bar chart of average marks in each subject.
averages = df[subjects].mean()
plt.figure(figsize=(8, 5))
bars = plt.bar(subjects, averages)
plt.title("Average Marks per Subject")
plt.xlabel("Subjects")
plt.ylabel("Average Marks")
plt.ylim(0, 100)
plt.grid(axis="y")
plt.legend([bars], ["Average marks"])
for bar in bars:
    plt.text(bar.get_x() + bar.get_width() / 2, bar.get_height() + 1,
             str(round(bar.get_height(), 1)), ha="center")
plt.tight_layout()
plt.savefig("average_subject_marks.png", dpi=300)
plt.close()

# Chart 2: Pie chart of grade distribution.
grade_counts = df["Grade"].value_counts().sort_index()
top_grade = grade_counts.idxmax()
explode = [0.1 if grade == top_grade else 0 for grade in grade_counts.index]
plt.figure(figsize=(7, 6))
plt.pie(grade_counts, labels=grade_counts.index, autopct="%1.1f%%",
        explode=explode, startangle=90)
plt.title("Student Grade Distribution")
plt.legend(grade_counts.index, title="Grades")
plt.tight_layout()
plt.savefig("grade_distribution.png", dpi=300)
plt.close()

# Chart 3: Histogram of overall percentages.
plt.figure(figsize=(8, 5))
plt.hist(df["Percentage"], bins=6, edgecolor="black")
plt.title("Distribution of Overall Percentages")
plt.xlabel("Percentage")
plt.ylabel("Number of Students")
plt.grid(axis="y")
plt.tight_layout()
plt.savefig("percentage_histogram.png", dpi=300)
plt.close()

df.to_csv("student_performance.csv", index=False)
print("\nSaved: average_subject_marks.png, grade_distribution.png, percentage_histogram.png")
print("Also saved student_performance.csv")
