def calculate_interest(p, r, t):
    return (p * r * t) / 100


principal = float(input("Enter principal amount: "))
rate = float(input("Enter rate of interest: "))
time = float(input("Enter time in years: "))

si = calculate_interest(principal, rate, time)

print("\n----- Interest Details -----")
print("Principal Amount:", principal)
print("Rate of Interest:", rate, "%")
print("Time:", time, "years")
print("Simple Interest:", si)
print("Total Amount:", principal + si)
