# create class
# funcion it will accespt args as aregument passss only number check it
# if all are numbers return sum of all nummbers
# and print it

class Calculator:
    
    def sum(self,*args):
        print("Args : ",args)
        total = 0
        for i in args:
            if type(i) == int or type(i) == float:
                total = total + i
            else:
                print("Invalid input : ",i)
        return total
    
c = Calculator()
print(c.sum(100,200,300,400,110.2,'shivam'))

#args use to pass multiple arguments in function and it will store in tuple form in args variable...
#kwargs it is used to pass multiple key value pair in function and it will store in dict form in kw args variable...