def calculate_result(m1, m2, m3):
    total = m1 + m2 + m3
    percentage = total / 3
    return total, percentage


name = input("Enter student name: ")

m1 = float(input("Enter English marks: "))
m2 = float(input("Enter Maths marks: "))
m3 = float(input("Enter Science marks: "))

total, percentage = calculate_result(m1, m2, m3)

print("\n----- Student Result -----")
print("Student Name:", name)
print("Total Marks:", total, "/ 300")
print("Percentage:", percentage, "%")

if percentage >= 75:
    print("Grade: A")
elif percentage >= 60:
    print("Grade: B")
elif percentage >= 40:
    print("Grade: C")
else:
    print("Grade: Fail")
