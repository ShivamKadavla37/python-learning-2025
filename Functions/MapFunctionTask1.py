# userwithcond = list(map(lambda x:len(x)>4,users))
# print(userwithcond)

# #filter

# userwithlen = filter(lambda i:len(i)>4,users)
# print(list(userwithlen))

names =["amit","neha","smruti","priya","ajna","amita","mayavati","sushila","radha","jay"]
# #nam ends with a

nameswitha = filter(lambda x:x.endswith("a"),names)
print(list(nameswitha))