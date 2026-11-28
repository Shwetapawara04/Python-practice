# Multiple Number Checker

def check_number(num):

    if num > 0:
        print("Positive Number")
    elif num < 0:
        print("Negative Number")
    else:
        print("Zero")

    if num % 2 == 0:
        print("Even Number")
    else:
        print("Odd Number")


n = int(input("How many numbers? "))

for i in range(n):
    num = int(input("Enter a number: "))

    print("\nResult:")
    check_number(num)
    print("----------------")
