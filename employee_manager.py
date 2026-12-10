# Write a Python program to create, add to, sort, and remove from an employee list.


def manage_employees(initial_employees, new_employee):
    employees = list(initial_employees)
    employees.append(new_employee)
    employees.sort()
    removed = employees.pop() if employees else None
    return employees, removed


if __name__ == "__main__":
    emp = ["Amit", "Rahul", "Sneha", "Priya"]
    print("Employee List:", emp)

    new_emp = input("Enter new employee name: ").strip()
    emp.append(new_emp)
    print("After adding new employee:", emp)

    emp.sort()
    print("Sorted Employee List:", emp)

    if emp:
        emp.pop()
    print("After deleting last employee:", emp)