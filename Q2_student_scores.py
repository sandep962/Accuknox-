import requests

url = "https://example.com/api/student-scores"

response = requests.get(url, timeout=10)
response.raise_for_status()
data = response.json()

import matplotlib.pyplot as plt

# Demo dataset
data = [
    {"name": "Rahul", "score": 85},
    {"name": "Priya", "score": 90},
    {"name": "Amit", "score": 75},
    {"name": "Sneha", "score": 95}
]

names = []
scores = []

for student in data:
    names.append(student["name"])
    scores.append(student["score"])

average = sum(scores) / len(scores)
print("Average score:", average)

plt.bar(names, scores)
plt.xlabel("Students")
plt.ylabel("Test Scores")
plt.title("Student Test Scores")
plt.ylim(0, 100)
plt.show()
