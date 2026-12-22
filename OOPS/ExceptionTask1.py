#declare tuple and add values to it and exception is caught when we try to change the value of tuple

tuple1 = (1, 2, 3)
print(tuple1)
try:
    tuple1[0] = 10  
except TypeError as e:
    print(e)

        