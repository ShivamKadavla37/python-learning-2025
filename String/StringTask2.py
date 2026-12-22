#name = "java"
#index
#check a -- index
#index = 1
#v = index = 2
#j = index = 0
#print(index)

name = input("Enter Your Name : ")
i = 0
index = input("Enter character to find index : ")
while i < len(name):
    if name[i] == index:
        print(f"Index of {index} is : {i}")
        break
    i += 1
else:
    print(f"{index} not found in {name}")
    
    
    