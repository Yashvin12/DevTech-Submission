def recursive_total(marks_list):
    if len(marks_list) == 0:
        return 0
    return marks_list[0] + recursive_total(marks_list[1:])


def calculate_percentage(total, max_marks):
    return round((total / max_marks) * 100, 2)


def calculate_grade(percentage, passing_marks=40):
    if percentage < passing_marks:
        return "F"
    elif percentage >= 90:
        return "A+"
    elif percentage >= 80:
        return "A"
    elif percentage >= 70:
        return "B"
    elif percentage >= 60:
        return "C"
    elif percentage >= 50:
        return "D"
    else:
        return "E"


bonus_add = lambda m: m + 2 if m <= 98 else 100

count = int(input("Enter number of subjects: "))
marks = []

for i in range(count):
    score = float(input(f"Enter marks for subject {i + 1} (out of 100): "))
    marks.append(score)

total_marks = recursive_total(marks)
max_total = count * 100
percent = calculate_percentage(total=total_marks, max_marks=max_total)
grade = calculate_grade(percent)

print("\nMarks:", marks)
print("Highest:", max(marks))
print("Lowest:", min(marks))
print("Total Marks:", total_marks, "/", max_total)
print("Percentage:", percent, "%")
print("Grade:", grade)
print("With 2 bonus marks each:", [bonus_add(m) for m in marks])
