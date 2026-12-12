number = int(input("Enter a 4-digit number: "))
print("Digits: ",number)

sum = 0
temp = number % 10
print(temp)

temp = temp // 10
print(temp)
sum = sum + temp

# temp = temp // 10
# print(temp)
# temp2 = temp2 % 10
# print(temp2)
# sum = sum + temp2