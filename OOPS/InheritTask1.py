#p -- >user -- >name
#c -- >employee, manager

#employee name-
#manager -- >name

class User:

    def _init_(self, name):
        print("parent const")
        self.name = name

class Employee(User):

    def _init_(self, name):
        super().__init__(name)

    def mark_Att(self):
        print("atte .. ",self.name)

class Manager(User):
    def _init_(self, name):
        super().__init__(name)

    def mark_Att(self):
        print("atte. .manager", self.name)

e = Employee("Raj")
e.mark_Att()
m = Manager("Shivam")
m.mark_Att()
