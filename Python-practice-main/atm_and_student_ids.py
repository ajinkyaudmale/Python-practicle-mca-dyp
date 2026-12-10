# a) ATM Security: Create a decorator that checks whether a user has entered the correct PIN before performing a transaction.  b) Create a generator to generate unique student IDs sequentially.
import functools


# Decorator to check PIN
def check_pin(func):
    @functools.wraps(func)
    def wrapper(*args, pin=None, **kwargs):
        entered_pin = pin if pin is not None else input("Enter your ATM PIN: ")
        if entered_pin == "1234":
            print("PIN verified successfully!")
            return func(*args, **kwargs)
        print("Incorrect PIN! Transaction denied.")
        return False
    return wrapper


def student_id_generator(prefix="STU", start=1):
    student_number = start
    while True:
        yield f"{prefix}{student_number:03d}"
        student_number += 1


# Transaction function
@check_pin
def transaction():
    print("Transaction successful!")
    print("Please collect your cash.")


if __name__ == "__main__":
    transaction()
    student_ids = student_id_generator()
    print("Next Student ID:", next(student_ids))