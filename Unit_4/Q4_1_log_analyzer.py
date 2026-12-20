# Name: Bipasha Roy
# Roll Number: RU-25-10407
# Unit: 4
# Question Number: 4.1

from collections import Counter
from datetime import datetime
import re

log_lines = [
    "2026-12-01 09:00:00 INFO Server started successfully",
    "2026-12-01 09:05:00 INFO User login successful",
    "2026-12-01 09:10:00 WARNING High memory usage detected",
    "2026-12-01 09:15:00 INFO Database connection opened",
    "2026-12-01 09:20:00 ERROR Database connection failed",
    "2026-12-01 09:25:00 INFO Retry database connection",
    "2026-12-01 09:30:00 INFO User logout successful",
    "2026-12-01 09:35:00 WARNING Disk space is low",
    "2026-12-01 09:40:00 INFO Backup process started",
    "2026-12-01 09:45:00 INFO Backup process completed",
    "2026-12-01 09:50:00 ERROR File not found",
    "2026-12-01 09:55:00 INFO New user registered",
    "2026-12-01 10:00:00 WARNING Slow network connection",
    "2026-12-01 10:05:00 INFO Server response normal",
    "2026-12-01 10:10:00 INFO Database connection opened",
    "2026-12-01 10:15:00 ERROR Login service unavailable",
    "2026-12-01 10:20:00 INFO Service restarted",
    "2026-12-01 10:25:00 WARNING High CPU usage detected",
    "2026-12-01 10:30:00 INFO Report generated",
    "2026-12-01 10:35:00 INFO Server stopped"
]

with open("server.log", "w") as file:
    for line in log_lines:
        file.write(line + "\n")

with open("server.log", "r") as file:
    content = file.read()

lines = content.splitlines()
words = re.findall(r"\b[A-Za-z]+\b", content.lower())
severity_count = {"INFO": 0, "WARNING": 0, "ERROR": 0}

for line in lines:
    for severity in severity_count:
        if severity in line:
            severity_count[severity] += 1

top_words = Counter(words).most_common(5)

report = []
report.append("SERVER LOG ANALYSIS REPORT")
report.append("==========================")
report.append("Total lines: " + str(len(lines)))
report.append("Total words: " + str(len(words)))
report.append("Total characters: " + str(len(content)))
report.append("")
report.append("Severity counts:")
for severity, count in severity_count.items():
    report.append(severity + ": " + str(count))

report.append("")
report.append("Top 5 frequent words:")
for word, count in top_words:
    report.append(word + ": " + str(count))

with open("report.txt", "w") as file:
    file.write("\n".join(report))

with open("audit.txt", "a") as file:
    file.write("Report generated on " + datetime.now().strftime("%Y-%m-%d %H:%M:%S") + "\n")

print("\n".join(report))
print("\nFiles created: server.log, report.txt and audit.txt")
