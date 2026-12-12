foods = ['pizza','falafel','sushi','pasta']


def main():
    show_info(foods)
    changeFood = input("Replace sushi with: ")
    foods [2]= changeFood
    num1 = input('Your new number one: ')
    foods.insert(0,num1)

    show_info(foods)
    





def show_info(foods):
    print('foods:',foods)
    print('First:', foods[0])
    print('Last:', foods[-1])
    print('Number of foods:', len(foods))

main()