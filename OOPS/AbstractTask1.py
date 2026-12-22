# If students need to implement OOP concepts themselves, give projects where overloading, overriding, constructors, inheritance, etc. are naturally required.
# 1. Food Delivery App 🍔
# Classes:
# User
# Restaurant
# Order
# Concepts:
# Constructor → create user/order
# Overriding → calculate_bill()
# Normal Order
# Premium Order
# Overloading → add_item()
# by item name
# by item name + quantity

class User:
    def __init__(self,name):
        self.name = name
        
class Restaurant:
    def __init__(self,name):
        self.name = name
        self.menu = {}
    def add_item(self,item_name,price):
        self.menu[item_name] = price
        
class Order:
    def __init__(self,user,restaurant):
        self.user = user
        self.restaurant = restaurant
        self.items = []
    def add_item(self,item_name,quantity=1):
        if item_name in self.restaurant.menu:
            self.items.append((item_name, quantity))
        else:
            print(f"{item_name} is not available in the menu.")
    def calculate_bill(self):
        total = 0
        for item_name, quantity in self.items:
            total += self.restaurant.menu[item_name] * quantity
        return total
    
# Example Usage
user1 = User("Shivam")
restaurant1 = Restaurant("Pizza Place")
restaurant1.add_item("Margherita Pizza", 10)
restaurant1.add_item("Pepperoni Pizza", 12)
order1 = Order(user1, restaurant1)
order1.add_item("Margherita Pizza", 2)
order1.add_item("Pepperoni Pizza", 1)
print(f"Total Bill for {user1.name}: {order1.calculate_bill()}/-")
