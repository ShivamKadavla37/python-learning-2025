'''
IF-ELSE.ATM        We Made Bsic ATM Simulator
 
'''

balance = 50000
print("Welcome to Bsic ATM Simulator")
print("1. Deposit")
print("2. Withdraw")
print("3. Check Balance")

choice = int(input("Enter your choice (1-3): "))


if choice == 1:
    print(" ----- Deposit Section ----- ")
    amount = int(input("Enter deposit amount: ") )
    if amount > 0:
        balance = balance + amount 
        print("Your Current Balance : ",balance)
    else:
        print("Invalid Deposit amount .... ")
elif choice == 2:
    print(" ------ Withdraw Section -------- ")
    amount = int(input("Enter withdraw amount: "))
if amount <= balance:
    if amount%100 == 0: 
        balance = balance - amount 
        print("Your Current Balance : ", balance)
    else:
        print("Please, Enter amount which is multiply by 100 .. ")

        print("Insuffiecient Balance ..... ")
elif choice == 3:
    print("Your current Balance: ",balance)
else:
    print("Invalid choice, please enter a valid choice... ")