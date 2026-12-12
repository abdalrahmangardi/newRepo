weight = float(input("Enter your weight in kilograms: "))
height = float(input("Enter your height in meters: "))
bodyMassIndex = weight / (height**2)

print(f"Your BMI is {bodyMassIndex:.1f}")

if bodyMassIndex < 18.5:
    print("Category: Underweight")
elif bodyMassIndex >=18.5 and bodyMassIndex < 25:
    print("Category: Normal weight")
elif bodyMassIndex >= 25 and bodyMassIndex < 30:
    print("Category: Overweight")
elif bodyMassIndex > 30:
    print("Category: Obese")

