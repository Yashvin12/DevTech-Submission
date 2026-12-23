# Student & Internship Management System

Python Programming Practical Assignment using Python's standard library only.

## Folder Structure

```
Task2/
  README.md
  practical_tasks/
    task1_personal_info.py
    task2_arithmetic_comparison.py
    task3_even_odd.py
    task4_largest_number.py
    task5_multiplication_table.py
    task6_reverse_palindrome.py
    task7_crud_list_dict.py
    task8_marks_grade.py
    task9_student_class.py
    task10_inheritance_polymorphism.py
    task11_file_handling.py
    task12_exception_handling.py
    task13_menu_app.py
  project/
    __init__.py
    models.py
    validators.py
    storage.py
    main.py
    data/
      students.json
```

## Practical Tasks

1. `task1_personal_info.py` - Variables, data types, and type casting.
2. `task2_arithmetic_comparison.py` - Arithmetic and comparison operations.
3. `task3_even_odd.py` - Even/odd and positive/negative check using `if`/`else` and nested `if`.
4. `task4_largest_number.py` - Largest of three numbers using logical conditions.
5. `task5_multiplication_table.py` - Multiplication tables using `for`, `while`, and nested loops.
6. `task6_reverse_palindrome.py` - String reversal and palindrome check.
7. `task7_crud_list_dict.py` - CRUD operations using lists, dictionaries, tuples, sets, and comprehensions.
8. `task8_marks_grade.py` - Functions, recursion, lambda, default/keyword arguments for marks and grade calculation.
9. `task9_student_class.py` - `Student` class with constructor, class variable, encapsulation, and methods.
10. `task10_inheritance_polymorphism.py` - Abstract base class, inheritance, method overriding, and polymorphism.
11. `task11_file_handling.py` - Write, append, and read student records in a text file.
12. `task12_exception_handling.py` - `try`, `except`, `else`, and `finally` for invalid input handling.
13. `task13_menu_app.py` - Menu-driven application using functions, loops, and `match-case`.

## Main Project Features

- Register new students with validation (ID, email, phone)
- View all student details
- Search student by ID
- Update student information
- Delete student records
- Register students for internship programs
- Mark and view attendance with percentage summary
- Add/update subject marks and view percentage and grade report
- Overall summary (courses, internship count, average percentage, top performer, pass/fail status)
- Persistent storage using JSON (`project/data/students.json`) and activity log (`project/data/activity.log`)

## How to Run

Requires Python 3.10 or higher.

Run any practical task:

```bash
python practical_tasks/task1_personal_info.py
```

Run the Student & Internship Management System:

```bash
python project/main.py
```
