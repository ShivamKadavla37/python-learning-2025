class Vehicle:
    def __init__(self, engine,seat,type):
        print("defult constructor of Vehicle class")
        self.engine = engine;
        self.seat = seat;
        self.type = type;
            
            
class Car(Vehicle):
    def __init__(self,engine,seat,type):
        print("car class called...")
        super().__init__(engine,seat,type);
        
    def getVehicleInfo(self):
        print("Engine : ",self.engine)
        print("Seat : ",self.seat)
        print("Type : ",self.type)
 
c = Car("BS6",5,"SUV")
c.getVehicleInfo()

#why error occur this AttributeError: 'Car' object has no attribute 'getVehicleInfo'
#because we define getVehicleInfo function inside __init__ function of Car class so it is local to __init__ function only and it can not access outside of __init__ function. so we need to define getVehicleInfo function outside of __init__ function of Car class.