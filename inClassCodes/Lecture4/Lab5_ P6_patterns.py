size = int(input("Enter size : "))
print('square : \n')
for i in range(0,size):
    for j in range(size,0, -1):
        print("*",end="")
    print()  



print('Triangle : \n')

for i in range(1,size+1):
    for j in range(1,i+1):
        print(j,end=" ")
    print()        
