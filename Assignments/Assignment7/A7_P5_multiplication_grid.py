gridSize = int(input("Enter the grid size: "))
mul = 1
for i in range(1,gridSize + 1):
    for j in range(1,gridSize + 1):
        print((j) * mul, end='\t')
    print()
    mul += 1


    