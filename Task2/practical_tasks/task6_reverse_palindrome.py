text = input("Enter a string: ")

cleaned = text.strip()
reversed_text = cleaned[::-1]

loop_reverse = ""
for ch in cleaned:
    loop_reverse = ch + loop_reverse

print("Original string:", cleaned)
print("Reversed (slicing):", reversed_text)
print("Reversed (loop):", loop_reverse)

check_text = cleaned.lower().replace(" ", "")
if check_text == check_text[::-1]:
    print("It is a palindrome")
else:
    print("It is not a palindrome")
