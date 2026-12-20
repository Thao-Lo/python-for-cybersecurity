# a nested condition is an if statement inside another if statement

username = input("Enter username: ")
password = input("Enter password: ")

if username == "admin":
    if password =="admin123":
        print("Access granted")
    else:
        print("Incorrect Password")
else:
    print("Unknown username")
