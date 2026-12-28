p_amount = int(input("Enter the principal amount: "))
rate = int(input("Enter the rate of interest: "))
time = int(input("Enter time in years: "))
simple_interest = p_amount * rate * time / 100
print("Simple Interest =", simple_interest)
total = p_amount + simple_interest
print("Total Amount =", total)
