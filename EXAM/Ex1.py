correct_password = "hello123"
max_attempts = 3
attempts = 0

while attempts < max_attempts:
    password = input("Enter password: ")

    if password == correct_password:
        print("Access Granted")
        break
    else:
        print("Access Denied")
        attempts += 1

        if attempts == max_attempts:
            print("Account Locked")
