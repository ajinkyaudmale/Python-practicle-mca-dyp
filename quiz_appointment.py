# Random Quiz Generator Use the random module to: • Generate a random question number from 1–20. • Select a random question from a list. • Display the selected question.  Appointment Reminder Use the datetime module to: • Accept today's date. • Calculate an appointment date after 15 days. • Display both dates.
import random
from datetime import date, datetime, timedelta

# List of questions
questions = [
    "What is Python?",
    "What is a list?",
    "What is a tuple?",
    "What is a dictionary?",
    "What is a set?",
    "What is a loop?",
    "What is a function?",
    "What is a variable?",
    "What is a string?",
    "What is a class?"
]

def generate_quiz_question(question_list):
    question_number = random.randint(1, 20)
    question = random.choice(question_list)
    return question_number, question


def calculate_appointment_date(today, days=15):
    return today + timedelta(days=days)


if __name__ == "__main__":
    num, question = generate_quiz_question(questions)
    print("Random Question Number:", num)
    print("Selected Question:", question)

    today_text = input("Enter today's date (YYYY-MM-DD): ").strip()
    try:
        today = datetime.strptime(today_text, "%Y-%m-%d").date()
    except ValueError:
        print("Invalid date. Using today's system date.")
        today = date.today()

    appointment = calculate_appointment_date(today)
    print("Today's Date:", today.isoformat())
    print("Appointment Date:", appointment.isoformat())