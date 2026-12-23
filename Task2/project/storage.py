import json
import os
from datetime import datetime
from models import Student, InternStudent

DATA_DIR = os.path.join(os.path.dirname(__file__), "data")
DATA_FILE = os.path.join(DATA_DIR, "students.json")
LOG_FILE = os.path.join(DATA_DIR, "activity.log")


def ensure_data_dir():
    if not os.path.exists(DATA_DIR):
        os.makedirs(DATA_DIR)


def load_students():
    ensure_data_dir()
    if not os.path.exists(DATA_FILE):
        return []
    try:
        with open(DATA_FILE, "r") as f:
            records = json.load(f)
    except (json.JSONDecodeError, FileNotFoundError):
        return []

    students = []
    for item in records:
        if item.get("internships"):
            students.append(InternStudent.from_dict(item))
        else:
            students.append(Student.from_dict(item))
    return students


def save_students(students):
    ensure_data_dir()
    data = [s.to_dict() for s in students]
    with open(DATA_FILE, "w") as f:
        json.dump(data, f, indent=4)


def append_log(message):
    ensure_data_dir()
    time_text = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    with open(LOG_FILE, "a") as f:
        f.write(f"[{time_text}] {message}\n")


def student_generator(students):
    for student in students:
        yield student
