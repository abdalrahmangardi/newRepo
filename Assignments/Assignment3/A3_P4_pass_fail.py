score1 = float(input("Enter score 1: "))
score2 = float(input("Enter score 2: "))
score3 = float(input("Enter score 3: "))

average = (score1 + score2 + score3)/3
print(f"Average: {average:.2f}")

if average >= 60:
    print("PASS")
else:
    print("FAIL")    
