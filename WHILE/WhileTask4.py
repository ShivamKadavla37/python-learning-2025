default_balance = 10000
chance = 3

while True:
    balance = int(input("Enter Balance: "))

    if balance >= default_balance:
        print("Account open.")
        break
    else:
        chance -= 1
        print("Invalid balance")

        if chance == 0:
            print("Try again later")
            break
       

