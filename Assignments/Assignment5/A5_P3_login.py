userName = 'admin'
PassWord = 'Py@2026'

userNameEntered = input("Username: ")
passWordEntered = input("Password: ")

if (PassWord == passWordEntered) and (userName == userNameEntered):
    print("Login successful. Welcome, admin!")
elif (PassWord != passWordEntered) and (userName == userNameEntered):
    print("Wrong password.") 
elif (userName != userNameEntered):
    print("Unknown username.") 