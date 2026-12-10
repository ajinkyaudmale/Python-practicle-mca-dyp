# A college stores student names and marks. Write a Python program to sort students by marks in descending order using a lambda function.
# Create a list of students with their marks
students = [
    ("Asha", 85),
    ("Ravi", 70),
    ("Meera", 95),
    ("Kiran", 60),
    ("Neha", 78)
]

# Sort students by marks in descending order using lambda
students.sort(key=lambda x: x[1], reverse=True)

# Display sorted students
print("Students Sorted by Marks (Descending Order):")

for name, marks in students:
    print(name, ":", marks)