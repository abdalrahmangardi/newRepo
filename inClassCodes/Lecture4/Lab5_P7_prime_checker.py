wholeNumber = int(input("enter a whole number : "))
count = 0
for i in range(1, wholeNumber + 1):
    if wholeNumber % i == 0:
        count += 1

if count == 2:
    print(f"{wholeNumber} is prime number")
else:
    print(f"{wholeNumber} is not prime number")