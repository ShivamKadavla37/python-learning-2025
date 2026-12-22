#find num of vowless in string in small case

# data = "Hi i am Shivam From Ahmedabad"
# count = 0
# i = 0
# while i < len(data):
#     if data[i] == ' ':
#         count += 1
#     i += 1
# print("No of spaces:", count)

data = input("Please enter your string: ")
count = 0
i = 0
while i < len(data):
    if data[i] in 'aeiou':
        count += 1
    i += 1
print("No of vowels:", count)
