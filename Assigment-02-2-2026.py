password = input("Create password: ")

if len(password) < 8:
    print("Password too short")
    exit()

if password.isalpha() or password.isdigit():
    print("Password should contain letters and numbers")
    exit()

print("Password saved")

login = input("Enter password: ")

if login == password:
    print("Login successful")
else:
    print("Wrong password")
