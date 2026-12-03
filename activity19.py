from getpass import getpass
isLogin = False
loginAttempt = 0 

u = "PelepPogi"
p = "123"

while isLogin == False:

    username = input("Enter Usernmae: ")
    password = getpass("Enter Password: ")

    if username == u and password == p:
        print("Login Successful ")
        print("Login attempt: ", loginAttempt)
        isLogin = True
    else: 
        print("Incorrect Username and Password \nPlease Log in again")
        loginAttempt += 1
        isLogin = False