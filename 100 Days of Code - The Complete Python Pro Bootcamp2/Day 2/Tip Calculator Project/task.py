print("Welcome to the tip calculator!")
bill = float(input("What was the total bill? $"))
tip = int(input("What percentage tip would you like to give? 10 12 15 "))
people = int(input("How many people to split the bill? "))
tip_calculation = bill / people
percentage = tip / 100
total = tip_calculation * (1 + percentage)
print(f"Each person should pay {total:.2f}")