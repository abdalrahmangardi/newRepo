accountBalance = 350.75
correctPIN = 4321
transaction = "none"

print("=============================")
print("    Welcome to PyBank ATM")
print("=============================")

userPIN = int(input("Enter your 4-digit PIN: "))

if userPIN != correctPIN:
    print("Incorrect PIN. Your card has been retained.",'\n',"Thank you for banking with PyBank. Goodbye!",sep='')
else:
    print("1) Check balance",'\n',"2) Withdraw cash",'\n',"3) Deposit money",sep='')
    choice = int(input("Choose an option(1-3): "))
    if choice == 1:
        print(f"Your balance is: ${accountBalance:,.2f} ")
    elif choice == 2:
        amount = int(input("Amount to withdraw (multiplies of $20): $"))
        if (amount > 0 ) and (amount % 20 == 0) and (amount < 500) and (amount < accountBalance):
            accountBalance = accountBalance - amount
            print(f"please take your cash. New balance: ${accountBalance:,.2f}")
            askReceipt = input("Would you like a receipt? (y/n): ")
            if askReceipt == 'y' or askReceipt == 'Y':
                transaction = "Withdrawal"
                print("-------RECEIPT-------")
                print(f"Transaction:\t{transaction}",'\n',f"Amount:\t\t${amount:,.2f}",'\n',f"Balance:\t${accountBalance:,.2f}",sep="")
                print("---------------------")
                print("Thank you for banking with PyBank. Goodbye!")
        elif (amount < 0 ):
            print("Amount can't be negative")
        elif (amount % 20 != 0):
            print("Amount must be a multiple of $20.")
        elif (amount > 500):
            print("Amount can't be more than $500.")
        elif (amount > accountBalance):
            print("Amount can't be more than your balance.")
    elif choice == 3:
        amount = float(input("Amount to deposit: $"))
        if (amount > 0) and (amount < 10000):
            accountBalance = accountBalance + amount
            print(f"Desposit accepted. New balance: ${accountBalance:,.2f}")
            askReceipt = input("Would you like a receipt? (y/n): ")
            if askReceipt == 'y' or askReceipt == 'Y':
                transaction = "Deposit"
                print("-------RECEIPT-------")
                print(f"Transaction:\t{transaction}",'\n',f"Amount:\t\t${amount:,.2f}",'\n',f"Balance:\t${accountBalance:,.2f}",sep="")
                print("---------------------")
                print("Thank you for banking with PyBank. Goodbye!")
            else: 
                print("Thank you for banking with PyBank. Goodbye!")
        elif (amount < 0): 
            print("can't input a negative amount")
            print ("Thank you for banking with PyBank. Goodbye!")
        elif (amount < 10000):
            print("Deposits over 10,000 must be made at a branch")
            print ("Thank you for banking with PyBank. Goodbye!")

    else:   
        print("Invalid option.") 
        print ("Thank you for banking with PyBank. Goodbye!")
