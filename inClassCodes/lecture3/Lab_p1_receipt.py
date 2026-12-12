itemName = input('Enter item name : ')
quantity = int(input('Enter quantity : '))
unitPrice = float(input('Enter unit price : '))




subTotal = quantity * unitPrice 

tax  = subTotal * (10/100)

total = subTotal + tax 
print("======== RECEIPT ========")
print("Item : ","\t",itemName)
print(f"Quantity : ","\t", quantity)
print(f"Unit price :\t ${unitPrice:.2f}")
print(f"Subtotal :\t ${subTotal:.2f}")
print(f"Tax (10%) :\t ${tax:.2f}")
print(f"Total :\t\t ${total:.2f}")
print("=========================")