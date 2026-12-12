num = int(input('Enter a number: '))
print(f"Multiplication table for {num}")
print('------------------------------')

for i in range(1,11):
    print(f"{num} x {i} = {num*i}")