username = "admin"
password = 1234

name = input("Enter username: ")
pas = input("Enter Password: ")

if name == username and pas == password:
    print("Login successful")
elif name != username and pas == password:
    print("Invalid username")
elif name == username and pas != password:
    print("Invalid password")
else:
    print("Invalid username and Password")          