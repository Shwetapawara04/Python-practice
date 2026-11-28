name = input("Enter student name: ")

m1 = float(input("Enter marks in English: "))
m2 = float(input("Enter marks in Maths: "))
m3 = float(input("Enter marks in Science: "))

total = m1 + m2 + m3
percentage = total / 3

print("\nStudent Result")
print("Name:", name)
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
