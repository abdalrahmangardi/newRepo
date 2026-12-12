marks = []
numberOfMarks = int(input("Enter the number of marks: "))

sum = 0
whereMarkIsUsed = []

for currentMark in range(numberOfMarks):
    enteredMark = float(input(f"Enter the mark {currentMark+1} : "))
    if enteredMark >= 45 and enteredMark <= 49:
        enteredMark = 50
        whereMarkIsUsed.append(currentMark + 1)
    marks.append(enteredMark)
    sum += enteredMark 


average = sum /(numberOfMarks)
marks.sort()
secondBiggestMark = marks[-2]
print(marks)
print(f"The second biggest mark is : {secondBiggestMark}")
print(f"The average of marks is : {average:.2f} ")
print(f"You used your 5 marks on the marks {whereMarkIsUsed}")
# You used your 5 marks on marks [1,2....]



