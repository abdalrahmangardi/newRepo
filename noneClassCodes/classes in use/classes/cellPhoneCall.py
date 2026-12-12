import cellPhone 

phone_list = []
phone = cellPhone.CellPhone('apple','Iphone',1000)
phone_list.append(phone)
max_price = float(input("Enter your max budget: "))
def print_affordable(phone_list,max_price):
    for phone in phone_list:
        if phone.get_retail_price() <= max_price:
            print(phone.get_manufact())
            print(phone.get_model())
            print(phone.get_retail_price())

print_affordable(phone_list,max_price)