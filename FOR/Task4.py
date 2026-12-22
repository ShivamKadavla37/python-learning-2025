#fibonaci

def fibonacci(n):
    a, b = 0, 1
    for _ in range(n):
        yield a
        a, b = b, a + b
num = int(input("Enter the number of terms: "))
print("Fibonacci sequence:")
for term in fibonacci(num):
    print(term, end=' ')
sp = int(input("Enter Sp : "))
ep = int(input("Enter Ep : "))
sum = 0
for i in range (sp,ep+1):
    sum = sum + i
print("Sum from " , sp , " to " , ep , " is : " , sum)
sp = int(input("Enter Sp : "))
ep = int(input("Enter Ep : "))
product = 1
for i in range (sp,ep+1):
    product = product * i
print("Product from " , sp , " to " , ep , " is : " , product)