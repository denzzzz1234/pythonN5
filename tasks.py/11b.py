valid = False
while valid == False: 
    print("What is the password? ")
    password = input()
    if (password) < 6 or (password) > 20:
        print("Password Invalid. ")
        print("Please enter a password between 6 and 20 characters")
    else:
        valid = True
print("Input is valid")  