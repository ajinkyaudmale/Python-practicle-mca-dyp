# Mini Student Records Processor-  Given marks = {"Asha": 82, "Ravi": 35, "Meera": 91, "Kiran": 58, "Neha": 40} Write a program that uses comprehensions to: a) Create a list of the squares of all even numbers from 1 to 20 using a list comprehension.  b) Create a dictionary containing only the students who have passed (marks >= 40).  c) Create a dictionary of student names append to their grades ("Distinction" for 75+, "Pass" for 40-74, "Fail" otherwise) using a conditional expression inside a dictionary comprehension.
# Given student marks
marks = {
    "Asha": 82,
    "Ravi": 35,
    "Meera": 91,
    "Kiran": 58,
    "Neha": 40
}

# a) List comprehension: Squares of even numbers from 1 to 20
squares = [i**2 for i in range(1, 21) if i % 2 == 0]

print("Squares of even numbers:", squares)


# b) Dictionary comprehension: Students who have passed
passed = {name: mark for name, mark in marks.items() if mark >= 40}

print("Passed Students:", passed)


# c) Dictionary comprehension with conditional expression
grades = {
    name: ("Distinction" if mark >= 75 else "Pass" if mark >= 40 else "Fail")
    for name, mark in marks.items()
}

print("Student Grades:", grades)