import math 
numberOfMinutes = int(input("Enter the number of minutes : " ))

numberOfDays =  numberOfMinutes // 1440

remainderAfterDays = numberOfMinutes % 1440 

numberOfHours = remainderAfterDays / 60

numberOfMinutesRemaining = remainderAfterDays % 60

print(f"{numberOfMinutes} minutes = {numberOfDays} days " ,f" {math.floor(numberOfHours):.0f} hours ",f" and {numberOfMinutesRemaining} minutes ",sep=',')

