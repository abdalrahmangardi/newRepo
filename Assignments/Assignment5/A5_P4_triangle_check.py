sideA = float(input("Enter side a: "))
sideB = float(input("Enter side b: "))
sideC = float(input("Enter side c: "))

if not (sideA > 0) and not (sideB > 0) and not (sideC > 0):
    print("Invalid: all sides must be positive.")
elif (sideA + sideB < sideC) or (sideA + sideC < sideB) or (sideB + sideC < sideA):
    print("Invalid: these sides cannot form a triangle.")
elif sideA == sideB == sideC:
    print("Equilateral triangle")
elif sideA == sideB:
    print("Isosceles triangle")
elif sideA == sideC:
    print("Isosceles triangle")
elif sideB== sideC:
    print("Isosceles triangle")
else: 
    print("Scalene triangle")        
