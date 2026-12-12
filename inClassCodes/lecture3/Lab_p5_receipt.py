number = int(input('Enter the first whole number : '))
op = (input('Enter the operator : '))
number2 = int(input('Enter the second whole number : '))


if (op == '/' or op == '//' or op == '%') and (number2 == 0) :
    print('Cannot divide by 0')
elif op == '/' :
    print(number / number2)
elif op == '*' :
    print(number * number2) 
elif op == '+' :
    print(number + number2) 
elif op == '-' :
    print(number - number2)  
elif op == '//' :
    print(number // number2)   
elif op == '%' :
    print(number % number2)     
elif op == '**' :
    print(number ** number2) 








