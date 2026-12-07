username=input("Enter the Username: ")
password=input("Enter the Password: ")
if username =="admin" and password=="py123":
    print("Login Sucessfull")
elif username !="admin" and password !="py123":
    print("Invalid Credentials")
elif username !="admin":
    print("Incorrect username")
elif password !="py123":
    print("Incorrect password")

