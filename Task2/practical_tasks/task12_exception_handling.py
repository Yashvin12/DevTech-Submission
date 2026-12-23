try:
    total = float(input("Enter obtained marks: "))
    max_marks = float(input("Enter maximum marks: "))
    percentage = (total / max_marks) * 100
except ValueError:
    print("Invalid input. Please enter numeric values only.")
except ZeroDivisionError:
    print("Maximum marks cannot be zero.")
else:
    print("Percentage:", round(percentage, 2), "%")
    if percentage >= 40:
        print("Result: Pass")
    else:
        print("Result: Fail")
finally:
    print("Execution finished")
