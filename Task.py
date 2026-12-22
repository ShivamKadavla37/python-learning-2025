# '''
# ecom :
# users.txt
# stock.txt
# id  name    price  qty
# 1   iPhone  2000   200
# enter product name :
# iPhone -> it is available price is 2000 -->
# please enter 1 for purchase...
# please enter your full name :
# Shivam Kadavla : if avialble welcome back if not add it in file and welcome to app...
# order.txt
# name             product   price
# Shivam Kadavla  iPhone    2000  
# stock should decrease...
# '''

# =========================
# Simple E-Commerce System
# =========================

import os

# ---------- Create Files If Not Exist ----------

if not os.path.exists("users.txt"):
    open("users.txt", "w").close()

if not os.path.exists("stock.txt"):
    with open("stock.txt", "w") as f:
        f.write("1,iPhone,2000,200\n")
        f.write("2,Samsung,1500,100\n")
        f.write("3,Laptop,5000,50\n")

if not os.path.exists("order.txt"):
    open("order.txt", "w").close()


# ---------- USER LOGIN ----------

name = input("Please enter your full name : ")

with open("users.txt", "r") as f:
    users = f.read().splitlines()

if name in users:
    print(f"\nWelcome back {name}!\n")
else:
    with open("users.txt", "a") as f:
        f.write(name + "\n")
    print(f"\nWelcome to app {name}!\n")


# ---------- DISPLAY STOCK ----------

print("========== AVAILABLE PRODUCTS ==========\n")

with open("stock.txt", "r") as f:
    stock_data = f.readlines()

products = []

for line in stock_data:
    data = line.strip().split(",")
    
    pid = data[0]
    pname = data[1]
    price = int(data[2])
    qty = int(data[3])

    products.append([pid, pname, price, qty])

    print(f"ID : {pid}")
    print(f"Name : {pname}")
    print(f"Price : {price}")
    print(f"Quantity : {qty}")
    print("-----------------------------")


# ---------- PRODUCT SEARCH ----------

product_name = input("\nEnter product name : ")

found = False

for product in products:

    pid = product[0]
    pname = product[1]
    price = product[2]
    qty = product[3]

    if pname.lower() == product_name.lower():

        found = True

        if qty > 0:

            print(f"\n{pname} is available")
            print(f"Price is {price}")

            choice = input("Please enter 1 for purchase : ")

            if choice == "1":

                # ---------- SAVE ORDER ----------

                with open("order.txt", "a") as f:
                    f.write(f"{name},{pname},{price}\n")

                # ---------- DECREASE STOCK ----------

                product[3] = qty - 1

                with open("stock.txt", "w") as f:

                    for p in products:
                        f.write(f"{p[0]},{p[1]},{p[2]},{p[3]}\n")

                print("\nOrder placed successfully!")
                print("Stock updated successfully!")

            else:
                print("\nPurchase cancelled")

        else:
            print("\nProduct out of stock")

        break


if not found:
    print("\nProduct not found")


# ---------- SHOW ORDERS ----------

print("\n========== ORDER HISTORY ==========\n")

with open("order.txt", "r") as f:
    orders = f.readlines()

for order in orders:
    data = order.strip().split(",")

    print(f"Name    : {data[0]}")
    print(f"Product : {data[1]}")
    print(f"Price   : {data[2]}")
    print("-----------------------------")
