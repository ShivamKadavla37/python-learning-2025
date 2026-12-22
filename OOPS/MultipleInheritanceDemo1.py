class Father:
    
    city = "dubai"
    vehicle = "car"
    def __init__(self):
        print("Father class constructor")
        self.amount = 100000
        self.property = "house"
        
class Mother:
    
    city = "mumbai"
    vehicle = "bike"
    def __init__(self):
        print("Mother class constructor")
        self.amount = 50000
        self.property = "flat"
        
class Child(Mother, Father):
    
    def __init__(self):
        print("Child class constructor")
        super().__init__()
        
    def getInfo(self):
        print("City:", self.city)
        print("Vehicle:", self.vehicle)
        print("Amount:", self.amount)
        print("Property:", self.property)
        
c = Child()
c.getInfo()