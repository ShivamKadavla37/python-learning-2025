#create dict user
user = {"name":"Shivam","age":18,"city":"Ahemdabad","Skill" :"Python","Degree":"B.Tech"}

file = open("files/user.txt","w")
file.write(str(user) + "\n")
file.close()