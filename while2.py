while True:
    correct_password = "sunset42"
    user_input = input("Enter a password: ")
    if user_input != correct_password:
        print("Incorrect password. Try again.")
    else:
        print("Access granted!")
        break
    
