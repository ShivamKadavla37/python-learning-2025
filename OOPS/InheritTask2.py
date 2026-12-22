#class ceo(grand class)
#class manager(parent class) use grand class properties and methods
#class employee(child class) use grand and parent class properties and methods

class CEO:
    def __init__(self, ceo_name):
        self.ceo_name = ceo_name

class Manager(CEO):
    def __init__(self, ceo_name, manager_name):
        super().__init__(ceo_name)
        self.manager_name = manager_name

class Employee(Manager):
    def __init__(self, ceo_name, manager_name, employee_name):
        super().__init__(ceo_name, manager_name)
        self.employee_name = employee_name

    def display(self):
        print("CEO:", self.ceo_name)
        print("Manager:", self.manager_name)
        print("Employee:", self.employee_name)

e = Employee("Shivam", "Elon", "Larry Page")
e.display()