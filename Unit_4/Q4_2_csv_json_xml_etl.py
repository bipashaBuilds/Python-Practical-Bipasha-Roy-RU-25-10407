# Name: Bipasha Roy
# Roll Number: RU-25-10407
# Unit: 4
# Question Number: 4.2

import csv
import json
import xml.etree.ElementTree as ET
from collections import defaultdict
from html import escape

records = [
    ["ID", "Name", "Branch", "Score", "Status"],
    ["101", "Aarav", "CSE", "86", "Pass"],
    ["102", "Meera", "AI/ML", "92", "Pass"],
    ["103", "Rohan", "CSE", "67", "Pass"],
    ["104", "Anaya", "ECE", "45", "Pass"],
    ["105", "Kabir", "AI/ML", "32", "Fail"],
    ["106", "Diya", "CSE", "78", "Pass"],
    ["107", "Ishaan", "ECE", "59", "Pass"],
    ["108", "Sana", "AI/ML", "88", "Pass"],
    ["109", "Vivaan", "CSE", "39", "Fail"],
    ["110", "Tara", "ECE", "73", "Pass"]
]

with open("students.csv", "w", newline="") as file:
    writer = csv.writer(file)
    writer.writerows(records)

students = []
with open("students.csv", "r") as file:
    reader = csv.DictReader(file)
    for row in reader:
        row["ID"] = int(row["ID"])
        row["Score"] = int(row["Score"])
        students.append(row)

scores = [student["Score"] for student in students]
print("Total records:", len(students))
print("Mean score:", round(sum(scores) / len(scores), 2))
print("Minimum score:", min(scores))
print("Maximum score:", max(scores))

group_scores = defaultdict(list)
for student in students:
    group_scores[student["Branch"]].append(student["Score"])

print("\nBranch-wise count and average:")
for branch, values in group_scores.items():
    print(branch, "Count:", len(values), "Average:", round(sum(values) / len(values), 2))

threshold = 50
cleaned_students = [student for student in students if student["Score"] >= threshold]

with open("students.json", "w") as file:
    json.dump(cleaned_students, file, indent=4)

root = ET.Element("Students")
for student in cleaned_students:
    student_element = ET.SubElement(root, "Student")
    for key, value in student.items():
        child = ET.SubElement(student_element, key)
        child.text = str(value)

tree = ET.ElementTree(root)
tree.write("students.xml", encoding="utf-8", xml_declaration=True)

html_rows = ""
for student in cleaned_students:
    html_rows += "<tr>" + "".join(
        "<td>" + escape(str(value)) + "</td>" for value in student.values()
    ) + "</tr>\n"

html_content = """<!DOCTYPE html>
<html>
<head>
<title>Student Report</title>
<style>
body { font-family: Arial; margin: 25px; }
table { border-collapse: collapse; width: 80%; }
th, td { border: 1px solid #777; padding: 8px; text-align: left; }
th { background-color: #dce6f1; }
</style>
</head>
<body>
<h2>Student Score Report</h2>
<p>Students with score 50 or above</p>
<table>
<tr><th>ID</th><th>Name</th><th>Branch</th><th>Score</th><th>Status</th></tr>
""" + html_rows + """</table>
</body>
</html>
"""

with open("students.html", "w") as file:
    file.write(html_content)

print("\nRecords with score", threshold, "or above:", len(cleaned_students))
print("Created students.csv, students.json, students.xml and students.html")
