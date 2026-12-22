n = int(input("Enter a number: "))

temp = n
sum = 0

digits = len(str(n))

while temp > 0:
    r = temp % 10
    sum = sum + (r ** digits)     
    temp = temp // 10

if sum == n:
    print(n, "is an Armstrong number")
else:
    print(n, "is not an Armstrong number")
