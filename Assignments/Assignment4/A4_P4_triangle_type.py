sideA = float(input("Enter side a: "))
sideB = float(input("Enter side b: "))
sideC = float(input("Enter side c: "))

if sideA == sideB == sideC:
    print("Equilateral triangle")
elif sideA == sideB:
        print("Isosceles triangle")
elif sideA == sideC:
        print("Isosceles triangle")
elif sideB== sideC:
        print("Isosceles triangle")
else: 
    print("Scalene triangle")        
