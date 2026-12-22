users = ["Satyam","Shivam","Rohit","Neil"]

users1 = map(lambda x:x.upper(),users)
print(users1) # <map object at 0x000001E9B8C3F430>

print(list(users1)) # ['SATYAM', 'SHIVAM', 'ROHIT', 'NEIL']