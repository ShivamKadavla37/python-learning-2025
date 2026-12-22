#task 1
#check string is palidrome or not using sllicing : naman

data = "naman"
print("Original String:", data)
reversed_data = data[::-1]
print("Reversed String:", reversed_data)
if data == reversed_data:
    print("The string is a palindrome.")
else:
    print("The string is not a palindrome.")