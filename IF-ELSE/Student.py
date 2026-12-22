print("---Student System---")
marks = int(input("Enter your marks: "))
income = int(input("Enter family income: "))

if marks >= 90:
    if marks < 0:
        print("Enter a valid marks ...")
        if income < 300000:
            print("You are eligible for the scholarship")
        else:
            print("You are not eligible for the scholarship")
elif marks >= 75:
     if marks < 0:
        print("Enter a valid marks ...")
        if income < 400000:
            print("You are partially eligible for scholarship")
        else:
            print("You are not partially eligible for scholarship")
elif marks >= 50:
     if marks < 0:
        print("Enter a valid marks ...")
        if income < 350000:
            print("You are quarterly eligible for scholarship")
        else:
            print("Sorry, you are not quarterly eligible for scholarship")
else:
    print("Sorry, you are not eligible for current scholarship ..... do hard work for scholarship")