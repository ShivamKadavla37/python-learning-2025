# infinite user name store:
# name ->raj -- >
# name -- > parth
# name -- >exit

# -- >run -- > name store -- > append ..


name = input("Enter your name : ")
while name.lower() != "exit":
    with open("files/usernames.txt","a") as f:
        f.write(name + "\n")
    name = input("Enter your name : ")

    
