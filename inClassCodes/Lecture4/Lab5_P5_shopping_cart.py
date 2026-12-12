keepGoing = 'y'
numberOfItems = 0
total = 0
subtotal = 0 
while keepGoing == 'y':
    numberOfItems +=1
    itemPrices = float(input("ENter item price : "))
    subtotal += itemPrices
    
    keepGoing = input("add another item (Enter y for yes ) : ")
    
total = subtotal
if subtotal >= 100:
    # total = subtotal * 0.1
    discount = subtotal / 10
    total = total - discount
else: 
    discount = 0   

# total = subtotal     
print(f"Items:\t\t{numberOfItems}")
print(f"Subtotal:\t${subtotal:.2f}")
print(f"Discount:\t${discount:.2f}")
print(f"Total:\t\t${total:.2f}")






    