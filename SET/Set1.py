data1 = {"Shivam","Satyam","Fenil","Zeel","Vansh"}
data2 = {"Vansh","Chirag","Vishwesh","Neel","Shivam"}

#x = data1.union(data2)
x = data1 | data2
print(x)

# x = data1.intersection(data2)
x = data1 & data2
print(x)

# x = data1.difference(data2)
x = data1 - data2
print(x)

x =data1.symmetric_difference(data2)
print(x)

data1.intersection_update(data2)
print(data1)

x = data1.issuperset(data2)
print(x)

x = data1.issubset(data2)
print(x)

