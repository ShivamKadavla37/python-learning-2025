#3 function
#1) accept 2 string argumenrt and retuen full NameError
#fname virat lname kohli virat kohli
def fname(fname, lname):
    return fname + " " + lname
name = fname("Shivam", "Kadavla")
print("Full Name:", name)


#2) accept list as argument and return sum of list dont use builtin sum function ..
def sumlist(lst):
    total = 0
    for num in lst:
        total += num
    return total
numbers = [10, 20, 30, 40, 50]
result = sumlist(numbers)
print("Sum of List:", result)
