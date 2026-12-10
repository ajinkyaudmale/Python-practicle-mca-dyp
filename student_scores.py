# Given the following data: students = [("Asha", 78, 85, 92),("Ravi", 65, 70, 58),          ("Meera", 88, 91, 79), ("Kiran", 45, 52, 61)] Write a program that uses only built-in functions to: a) Compute each student's total and average using sum (), len() and round(). b) Display the topper and the lowest scorer using max () and min() with the key argument. c) Print the students ranked by total marks (highest first) using sorted () and enumerate(). d) Pair each student name with their total using zip (() and build a dictionary from it using dict(). e) Use any () and all() to check whether (i) any student has scored below 50 in any subject and (ii) all students have an average above 60.
# Given student data
students = [
    ("Asha", 78, 85, 92),
    ("Ravi", 65, 70, 58),
    ("Meera", 88, 91, 79),
    ("Kiran", 45, 52, 61)
]

# a) Compute total and average of each student
totals = []
averages = []

print("Student Total and Average:")
for s in students:
    total = sum(s[1:])
    avg = round(total / len(s[1:]), 2)

    totals.append((s[0], total))
    averages.append((s[0], avg))

    print(s[0], "Total:", total, "Average:", avg)


# b) Display topper and lowest scorer
topper = max(totals, key=lambda x: x[1])
lowest = min(totals, key=lambda x: x[1])

print("\nTopper:", topper[0], "Total:", topper[1])
print("Lowest Scorer:", lowest[0], "Total:", lowest[1])


# c) Rank students by total marks using sorted() and enumerate()
ranked = sorted(totals, key=lambda x: x[1], reverse=True)

print("\nStudent Ranking:")
for rank, student in enumerate(ranked, start=1):
    print(rank, student[0], "Total:", student[1])


# d) Create dictionary using zip() and dict()
names = [s[0] for s in students]
total_marks = [t[1] for t in totals]

result = dict(zip(names, total_marks))

print("\nStudent Total Dictionary:", result)


# e) Use any() and all()

# (i) Check whether any student scored below 50 in any subject
below_50 = any(
    any(mark < 50 for mark in s[1:])
    for s in students
)

print("\nAny student scored below 50:", below_50)

# (ii) Check whether all students have average above 60
above_60 = all(avg > 60 for _, avg in averages)

print("All students have average above 60:", above_60)