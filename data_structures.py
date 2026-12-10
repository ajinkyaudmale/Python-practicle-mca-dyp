# a) Tuple: Create a tuple t = (10, 20, 30, 40, 50). Print its slice t[1:4] and show with a try/except block that tuples are immutable. Also show how to "modify" a tuple by converting it to a list and back.  b) Set: Given A = {1, 2, 3, 4} and B = {3, 4, 5, 6}, print the union, intersection, difference (A - B). Remove duplicates from [1, 2, 2, 3, 3] using a set.  c) Dictionary: Create a dictionary of three students and their marks. Add a new student, update one student's marks, delete one entry, and print all keys, values and key-value pairs
# a) TUPLE OPERATIONS

t = (10, 20, 30, 40, 50)

print("Original Tuple:", t)
print("Tuple Slice:", t[1:4])

# Demonstrate tuple immutability
try:
    t[1] = 100
except TypeError as error:
    print("Error:", error)

# Modify tuple by converting it into a list
lst = list(t)
lst[1] = 100
t = tuple(lst)

print("Modified Tuple:", t)


# b) SET OPERATIONS

A = {1, 2, 3, 4}
B = {3, 4, 5, 6}

print("\nUnion:", A | B)
print("Intersection:", A & B)
print("Difference (A - B):", A - B)

# Remove duplicates using set
numbers = [1, 2, 2, 3, 3]
unique = set(numbers)

print("Original List:", numbers)
print("List after removing duplicates:", unique)


# c) DICTIONARY OPERATIONS

students = {
    "Asha": 85,
    "Ravi": 70,
    "Meera": 90
}

print("\nOriginal Dictionary:", students)

# Add a new student
students["Kiran"] = 78

# Update marks
students["Ravi"] = 80

# Delete one entry
del students["Meera"]

print("Updated Dictionary:", students)

# Print all keys
print("Student Names:", students.keys())

# Print all values
print("Student Marks:", students.values())

# Print key-value pairs
print("Key-Value Pairs:", students.items())