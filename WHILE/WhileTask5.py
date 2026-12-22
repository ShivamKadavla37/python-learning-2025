'''
Docstring for WHILE.WhileTask5

please enter amount:999
500 * 1 = 1note
200 * 1 = 1 note

100 * 1 =1 note
50 * 1 = 1 note

20 * 2 = 2 note
5 * 1 = 1 note
'''

amount = int(input("Please enter amount: "))

notes = [500, 200, 100, 50, 20, 10, 5, 1]

for note in notes:
    if amount >= note:
        count = amount // note
        amount = amount % note
        print(f"{note} * {count} = {count} note")

