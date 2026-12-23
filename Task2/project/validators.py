import re
from datetime import datetime


def is_valid_id(student_id):
    return bool(re.match(r"^[A-Za-z0-9]+$", student_id))


def is_valid_email(email):
    return bool(re.match(r"^[\w\.-]+@[\w\.-]+\.\w+$", email))


def is_valid_phone(phone):
    return bool(re.match(r"^\d{10}$", phone))


def is_valid_date(date_text):
    try:
        datetime.strptime(date_text, "%Y-%m-%d")
        return True
    except ValueError:
        return False
