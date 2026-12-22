#create a list of 5 elements and access outof bound index to it and catch the exception

my_list = [1, 2, 3, 4, 5]
print(my_list)
try:
    print(my_list[10])  # This will raise an IndexError
except IndexError as e:
    print(e)
    
try:
    no1 = int(input("enter no 1:"))
    no2 = int(input("enter no 2:"))
    ans = no1 / no2 #exception
    print("ans = ",ans)

except ZeroDivisionError:
    print("can not divide by zero .. ")
except ValueError:
    print("check input .. ")
except:
    print("error .. ")
