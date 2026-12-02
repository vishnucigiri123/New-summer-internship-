username = "admin"
password = "1234"
attempts = 0
max_attempts = 3

while attempts < max_attempts:
    user = input("Enter username: ")
    pwd = input("Enter password: ")

    if user == username and pwd == password:
        print("Login Successful!")
        break
    else:
        attempts += 1
        print("Login Failed!")
        print("Attempts left:", max_attempts - attempts)

if attempts == max_attempts:
    print("Multiple Failed Attempts!")
    print("Account Locked Temporarily.")
