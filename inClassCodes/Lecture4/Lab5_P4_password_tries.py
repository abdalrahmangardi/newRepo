savedPassword = 'loop123'
tries = 3

while tries > 0:
    enteredPassword = input("enter pass : ")
    if enteredPassword == savedPassword :
        print("Access granted")
        tries = -tries
    else: 
        tries -= 1
        print(f"Wrong password. {tries} tries left.")
        if tries == 0:
            print("account locked. too many wrong attempts.")

        

