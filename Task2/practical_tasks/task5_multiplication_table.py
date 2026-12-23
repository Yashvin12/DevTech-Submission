num = int(input("Enter a number for multiplication table: "))

print("\nTable using for loop:")
for i in range(1, 11):
    print(num, "x", i, "=", num * i)

print("\nTable using while loop:")
j = 1
while j <= 10:
    print(num, "x", j, "=", num * j)
    j += 1
