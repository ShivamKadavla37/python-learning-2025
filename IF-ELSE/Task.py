bill = int(input("Enter units: "))

amount = 0

if bill <= 100:
    amount = bill * 5

elif bill <= 200:
    amount = (100 * 5) + (bill - 100) * 7

elif bill <= 300:
    amount = (100 * 5) + (100 * 7) + (bill - 200) * 10

else:
    amount = (100 * 5) + (100 * 7) + (100 * 10) + (bill - 300) * 15

print("Your bill is:", amount)
