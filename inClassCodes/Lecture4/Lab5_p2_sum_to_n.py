wholeNumber = int(input("ENter a positive number: "))
accumulator = 0
# while wholeNumber > 0:
#     accumulator += wholeNumber 

for i in range(0,wholeNumber+1):
    accumulator += i

print(accumulator)     