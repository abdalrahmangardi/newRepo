studentsNum = int(input("How many students? "))
runningTotal = 0.0
highestMark = 0.0 
passNum = 0
if studentsNum <= 0:
    print("There are no students.")
else:    
    for i in range(1, studentsNum + 1):
        mark = float(input(f'Mark for student {i}: '))
        runningTotal += mark
        if mark > highestMark :
            highestMark =mark 
        if mark >= 50:
            passNum += 1 
    print()
    averageMark = runningTotal/studentsNum
    print(f"Average mark: {averageMark:.1f}")
    print(f"Highest mark: {highestMark:.1f}")    
    print(f"Students who passed: {passNum} out of {studentsNum}") 