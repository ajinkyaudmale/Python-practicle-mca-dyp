# College Attendance System  Create a Python program to manage the attendance of students in a class. Requirements: 1. Create a list containing 5 student names.   13/10/2026  Dr. D. Y. Patil Pratishthan’s D. Y. Patil Institute of Master of Computer Applications & Management Sector No.29, Behind Akurdi Railway Station, Pradhikaran, Nigdi, Pune – 411044 Tel No: 020-27640998, 202737393, Fax no: 27653054, Website: www.dypimca.ac.in, Email: director@dypimca.ac.in 2. Display all students who are present.  3. Add a new student to the attendance list.  4. Remove a student who is absent.  5. Display the total number of students present.  6. Display the final attendance list.
# Create a list containing 5 student names
attendance = ["Asha", "Ravi", "Meera", "Kiran", "Neha"]

# Display all students who are present
print("Students Present:")
for student in attendance:
    print(student)

# Add a new student
new_student = input("\nEnter new student name: ")
attendance.append(new_student)

print("\nAfter adding new student:", attendance)

# Remove a student who is absent
absent = input("\nEnter absent student name: ")

if absent in attendance:
    attendance.remove(absent)
    print("Absent student removed successfully.")
else:
    print("Student not found in attendance list.")

# Display total number of students present
print("\nTotal Students Present:", len(attendance))

# Display final attendance list
print("\nFinal Attendance List:")
for student in attendance:
    print(student)