num = int(input("Enter a number: "))
fact = 1

for i in range(1, num + 1):
    fact *= i

print("Factorial:", fact)

# Factorial using function

def factorial(num):
    result = 1

    for i in range(1, num + 1):
        result = result * i

    return result

n = int(input("Enter a number: "))

print("Factorial:", factorial(n))
