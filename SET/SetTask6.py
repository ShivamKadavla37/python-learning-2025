fshop = {
    "Citrus Fruits": ["Orange","Lemon","Sweet Lime (Mosambi)","Grapefruit","Tangerine"],
    "Tropical Fruits": ["Mango","Pineapple","Papaya","Banana","Dragon Fruit"],
    "Berries": ["Strawberry","Blueberry","Raspberry","Blackberry"],
    "Stone Fruits": ["Peach","Plum","Cherry","Apricot"],
    "Pome Fruits": ["Apple","Pear","Quince"],
    "Melons": ["Watermelon","Muskmelon","Cantaloupe"],
    "Dry Fruits": ["Dates","Fig","Raisins"]
}

pri_stock = {
    "Orange": [60,100],
    "Lemon": [40,80],
    "Sweet Lime (Mosambi)": [70,90],
    "Grapefruit": [120,50],
    "Tangerine": [65,60],
    
    "Mango": [150,70],
    "Pineapple": [90,40],
    "Papaya": [50,60],
    "Banana": [30,150],
    "Dragon Fruit": [200,30],
    
    "Strawberry": [180,40],
    "Blueberry": [250,25],
    "Raspberry": [220,20],
    "Blackberry": [210,20],
    
    "Peach": [140,30],
    "Plum": [130,35],
    "Cherry": [300,20],
    "Apricot": [160,25],
    
    "Apple": [120,100],
    "Pear": [110,80],
    "Quince": [150,40],
    
    "Watermelon": [50,60],
    "Muskmelon": [70,50],
    "Cantaloupe": [80,45],
    
    "Dates": [300,40],
    "Fig": [350,30],
    "Raisins": [200,50]
}

name = input("Enter your name: ")
print("\nWelcome to Virtual Fruit Shop")

print("\nAvailable Cate:")
for cat in fshop:
    print("-", cat)

category = input("\nEnter cate name: ")

if category in fshop:
    
    print("\nFruits in this category:")
    for fruit in fshop[category]:
        price = pri_stock[fruit][0]
        stock = pri_stock[fruit][1]
        print(fruit, "- Price:", price, "- Stock:", stock)

    fname = input("\nEnter fruit name to buy: ")

    if fname in pri_stock:
        qty = int(input("How many quantity you want: "))
        
        price = pri_stock[fname][0]
        stock = pri_stock[fname][1]

        if qty <= stock:
            total = qty * price
            pri_stock[fname][1] -= qty

            print("Customer:", name)
            print("Fruit:", fname)
            print("Price:", price)
            print("Quantity:", qty)
            print("Total:", total)
            print("Remaining Stock:", pri_stock[fname][1])
        else:
            print("Sorry! Not enough stock.")
    
    else:
        print("Fruit not found")

else:
    print("Category not found")