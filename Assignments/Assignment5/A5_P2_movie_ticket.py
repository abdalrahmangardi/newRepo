customerAge = int(input("Enter your age: "))
isStudent = input("Are you a student? (yes/no): ")
isWeekend = input("Is it the weekend? (yes/no): ")

if customerAge < 0 or customerAge > 120:
    print("Invalid age.")
elif customerAge < 12 or customerAge > 65:
    price = 6
    # print(f"Ticket price: ${price:.2f}")
elif customerAge <= 25 and isStudent == 'yes':
    price = 8 
    # print(f"Ticket price: ${price:.2f}")
else: 
    price = 12
    # print(f"Ticket price: ${price:.2f}")


if isWeekend == 'yes':
    print(f"Ticket price: ${price+2:.2f}")
else:
    print(f"Ticket price: ${price:.2f}")
