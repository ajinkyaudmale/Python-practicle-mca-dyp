# Python Practice Programs

A collection of small, standalone Python examples covering lists, comprehensions,
tuples, sets, dictionaries, loops, decorators, generators, sorting, date arithmetic,
and a simple energy audit report.

## Requirements

- Python 3.7 or later
- No third-party packages are required

Run commands from this directory. For example:

```powershell
python employee_manager.py
```

Programs that request input will prompt in the terminal. The scripts can also be
run individually; they do not need to be launched in a particular order.

## Programs

| File | What it demonstrates |
| --- | --- |
| `employee_manager.py` | Adds a name to an employee list, sorts the list, and removes the last item. |
| `student_records.py` | Uses list and dictionary comprehensions to calculate even-number squares, filter passing students, and assign grade labels. |
| `data_structures.py` | Demonstrates tuple immutability, tuple/list conversion, set operations, duplicate removal, and dictionary updates. |
| `string_characters.py` | Reads a string and prints its characters in forward and reverse order using `while` loops. |
| `attendance.py` | Adds a student to an attendance list, removes a student reported absent, and displays the final count and list. |
| `student_scores.py` | Uses built-in functions to calculate totals and averages, find top and lowest scores, rank students, and check score conditions. |
| `execution_timer.py` | Defines a decorator that reports a function's execution time and returns its result. |
| `student_sort.py` | Sorts a list of students by marks in descending order with a `lambda`. |
| `atm_and_student_ids.py` | Demonstrates a PIN-checking decorator and a sequential student-ID generator. The PIN is a hard-coded demonstration value, not suitable for real authentication. |
| `quiz_appointment.py` | Selects a random quiz question and calculates an appointment date 15 days after a date entered as `YYYY-MM-DD`. |
| `energy_audit.py` | Validates energy readings, filters usage spikes, and prints an audit summary. Running this file also runs its assertion-based checks. |

## Running the checks

Check that all scripts have valid Python syntax:

```powershell
python -m compileall -q .
```

Run the energy audit's built-in checks:

```powershell
python energy_audit.py
```

The other files are instructional examples and can be verified by running them
individually and following any terminal prompts.
