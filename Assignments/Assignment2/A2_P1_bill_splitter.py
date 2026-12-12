mealCost = float(input("Enter meal cost : "))
tipPercentage = int(input("Enter tip percentage : "))
numberOfPeople = int(input("Enter number of people : "))

tip = (mealCost * tipPercentage) / 100 
total = tip + mealCost
costPerPerson = total / numberOfPeople

print(f"Meal cost:",f"\t${mealCost}")
print(f"Tip (%{tipPercentage}):",f"\t${tip}")

# print(f"Tip  (%{tipPercentage}): \t${tip:.2f}")
print(f"Total:",f"\t\t${total:.2f}")
print(f"Each of the {numberOfPeople} people pays ${costPerPerson:.2f}")
