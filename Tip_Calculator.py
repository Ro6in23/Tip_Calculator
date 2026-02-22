#Tip Calculator
print("Welcome to tip calculator!")
bill = float(input("What's the total bill?: $ "))
tip = float(input("What percentage tip would you like to give? 10,12, or 15?: "))
split = int(input("How many people are splitting this bill?: "))
total = (bill + bill * (tip/100)) / split
print(f"Your total bill is ${round(total,2)}")