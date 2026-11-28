def calculate_result(marks):
    total = sum(marks)
    percentage = total / len(marks)

    print("\n----- Student Result -----")
    print("Total Marks:", total)
    print("Percentage:", percentage, "%")
    print("Highest Marks:", max(marks))
    print("Lowest Marks:", min(marks))

    if percentage >= 75:
        print("Grade: A")
    elif percentage >= 60:
        print("Grade: B")
    elif percentage >= 40:
        print("Grade: C")
    else:
        print("Grade: Fail")


name = input("Enter student name: ")

marks = []

for i in range(3):
    mark = float(input(f"Enter subject {i+1} marks: "))

    if mark < 0 or mark > 100:
        print("Invalid marks! Enter marks between 0 and 100.")
        break

    marks.append(mark)

if len(marks) == 3:
    print("Student Name:", name)
    calculate_result(marks)
