import cellPhone

def make_list():
    phone_list = []
    for i in range(1):
        manufact = input(f'Enter the manufacturer for phone {i+1}: ')
        model = input(f'Enter the model for phone {i+1}: ')
        retail_price = float(input(f'Enter the retail price for phone {i+1}: $'))
        print('*********************************************************')
        phone_object = cellPhone.CellPhone(manufact,model,retail_price)
        phone_list.append(phone_object)
    return phone_list

def display_list(entered_phone_list):
    # return_phone_list = []
    # return_phone_list = make_list()
    for current_phone in range(len(entered_phone_list)):
        print(f'the phone manufacturer of phone {current_phone+1}:\t', entered_phone_list[current_phone].get_manufact())
        print(f'the phone model of phone {current_phone+1}:\t\t', entered_phone_list[current_phone].get_model())
        print(f'the phone retail price of phone {current_phone+1}:\t ${entered_phone_list[current_phone].get_retail_price():.2f}')
        print('______________________________________________')

def find_most_expensive(phone_list):
    highest_phone_retail_price = 0
    for current_phone_retail_price in range(len(phone_list)):
        if phone_list[current_phone_retail_price] > highest_phone_retail_price: 
            highest_phone_retail_price = phone_list[current_phone_retail_price]
            rightIndex = current_phone_retail_price
    return phone_list[rightIndex]

def apply_discount(phone_list,percent):
    for current_phone_retail_price in range(len(phone_list)):
        phone_list[current_phone_retail_price].set_retail_price(phone_list[current_phone_retail_price]*percent/100) 
    # display_list()
    for phone in phone_list:
        print (phone.get_manufact)

def main():
    phone_returned_list = []
    phone_returned_list = make_list()
    display_list(phone_returned_list)
    find_most_expensive(phone_returned_list)
    enter_discount_precentage = int(input('Enter the discount percentage: '))
    apply_discount(phone_list,enter_discount_precentage)
if __name__ == '__main__':
    main()