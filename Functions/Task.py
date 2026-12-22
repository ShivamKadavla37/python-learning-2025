#build 3 function 
#function1 take list as parameter and return tuple
def listtotuple(list):
    return tuple(list)
mylist = [1, 2, 3, 4, 5]
ans = listtotuple(mylist)
print("Tuple:", ans)

#function2 take dictonary as parameter and return list of keys
def dictkeys(dict):
    return list(dict.keys())
mydict = {'a': 1, 'b': 2, 'c': 3}
keys = dictkeys(mydict)
print("Keys:", keys)

#function3 take tuple as parameter and return list of values
def tupletolist(tup):
    return list(tup)  
mytuple = (10, 20, 30, 40, 50)
values = tupletolist(mytuple)
print("List:", values)

 
