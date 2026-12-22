#check palindrome string or not

name = input("Enter a string: ")
rev_name = ""
i = len(name) - 1
while i >= 0:
    rev_name += name[i]
    i -= 1
if name == rev_name:
    print(name, "is a palindrome string")
else:
    print(name, "is not a palindrome string")