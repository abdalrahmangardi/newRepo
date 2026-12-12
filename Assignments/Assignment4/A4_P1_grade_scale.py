score = float(input("Enter the test score (0-100): "))

if score > 100:
    print("Invalid score: it cannot be more than 100.")
elif score < 0:
    print("Invalid score: it cannot be less than 0.")
elif score >= 90 and score <= 100:
    print("Grade : A ")
elif score >= 80 and score <= 89.9:
    print("Grade : B ")
elif score >= 70 and score <= 79.9: 
    print("Grade : C ")
elif score >= 60 and score <= 69.9: 
    print("Grade : D ")
elif score < 60 : 
    print("Grade : F ")




