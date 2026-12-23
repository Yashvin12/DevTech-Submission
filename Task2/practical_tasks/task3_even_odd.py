num = int(input("Enter a number: "))

if num % 2 == 0:
    print(num, "is Even")
else:
    print(num, "is Odd")

if num != 0:
    if num > 0:
        print(num, "is Positive")
    else:
        print(num, "is Negative")
else:
    print("The number is Zero")
