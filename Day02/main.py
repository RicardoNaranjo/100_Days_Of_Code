print("Welcome to the tip calculator!")
total_bill = float(input("What was the total bill? $"))
tip = int(input("How much tip would you like to give? 10, 12 or 15? "))
people = int(input("How many people to split the bill? "))

x = total_bill
t = tip
p = people
r = x * (1 + t / 100) / p

# Format to 2 decimal places
final_amount = "{:.2f}".format(r)
print(f"Each person should pay: ${final_amount}")