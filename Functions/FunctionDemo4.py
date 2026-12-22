def getUserdata(x,**kwargs):
    print("Kwars : ", kwargs)
    print("X : ", x)
    
getUserdata(99.99,rollno = 101,name = "Shivam", branch = "cse")
    
    
def getData(*args,**kwargs):
    print(args)
    print(kwargs)
    
getData(12,name = "Shivam",marks = 99.99)