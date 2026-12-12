x = float(input("Enter x : "))
y = float(input("Enter y : "))

if x == 0 and y == 0:
    print("The point is on the origin")
elif x == 0: 
     print("The point is on the y axis")
elif y == 0: 
     print("The point is on the x axis") 
elif x > 0 and y > 0: 
     print("The point is on the Quadrant I") 
elif x < 0 and y > 0: 
     print("The point is on the Quadrant II")  
elif x < 0 and y < 0: 
     print("The point is on the Quadrant III")
elif x < 0 and y < 0: 
     print("The point is on the Quadrant IV")                   
                      
                         
   