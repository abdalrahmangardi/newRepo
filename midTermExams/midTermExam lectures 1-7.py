# write a python program that allows a shop keeper to make a list of products, 
# And puts all the products he wants, Then sorts, And can search for the product in the list

# Make an empty list called products
# ask the user to input the product, Until he decides to stop:
# sort the products alphabetically
# display the total number of products
# search for a product, If the product exists, Display it's postition in the list, Other wise, Display appropriate message.

products = []
addAnother = 'y'
while addAnother == 'y':
    addedProduct = input("Enter product name: ")
    products.append(addedProduct)
    addAnother = input("Add another product? (y/n) : ")



def show_products(products):
    products.sort()
    print(products)
    print("The number of products is: ", len(products))
    productSearch = input("Enter product to search: ")
    # if products.index(productSearch) >= 0 or products.index(productSearch) <= len(products):
    # This one works logically, But if the index isn't in list, It will display an error and stop the program.
    if productSearch in products:
        print("Product exists at: ", products.index(productSearch))
    else: 
        print("Product doesn't exist in the list")

    
show_products(products)

