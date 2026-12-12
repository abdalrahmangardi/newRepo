conversionNum = 0
keep_going = 'y'
while keep_going == 'y':
    c = int(input("Enter a temperature in Celsius: "))
    f = c * 9 / 5 + 32
    print(f"{c:.1f} C is {f:.1f} F")
    keep_going = input("Convert another temperature? (Enter y for yes): ")
    conversionNum += 1 
print(f"You converted {conversionNum} temperature(s). Goodbye!")    
