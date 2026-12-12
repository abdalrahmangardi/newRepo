purchaseAmount = float(input("Enter the purchase amount: "))

if purchaseAmount >= 500:
    discount = 10
    discountedAmount = purchaseAmount / discount
    total = purchaseAmount - discountedAmount

else:
    discount = 0
    discountedAmount = discount
    total = purchaseAmount - discountedAmount
    
print(f"Subtotal:\t ${purchaseAmount:.2f}")    
print(f"Discount:\t ${discountedAmount:.2f}")    
print(f"Total:\t\t ${total:.2f}") 
