startinBalance = int(input("starting balance: $"))
yearlyIntrest = int(input("Yearly intrest rate (%): "))
savingGoal = int(input("Saving Goal : $"))

yearcounter = 0
currentBalance = startinBalance
while currentBalance < savingGoal:
    yearcounter += 1
    currentBalance = currentBalance + currentBalance * (yearlyIntrest / 100)
print(f"after {yearcounter} years, You'll have ${currentBalance:,.2f}")