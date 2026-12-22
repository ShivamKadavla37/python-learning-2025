# get name from user and add it to list
# eg:
# enter name : r@m -- >
# enter name : raj -- >
# enter name : exit -- > break

# print
#for name input use while loop and when name == exit break loop and print all names

names = []
while True:
    name = input("Enter name (or type 'exit' to finish): ")
    if name.lower() == 'exit':
        break
    names.append(name)
print("Names entered:")
for n in names:
    print(n)
    