choice  = input("Enter a choice : ")

match choice:
    case 'y' | 'Y' | 'yes' | 'YES':
        print("You agreed")
    case 'n' | 'N' | 'no' | 'NO':   
        print("You disagreed")
    case _:
        print("Invalid Input")