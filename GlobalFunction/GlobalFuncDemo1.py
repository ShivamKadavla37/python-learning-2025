users = ["amit","sumit","raj","parth"]
marks = [23,23,24,21,19]
age = [19,20,19,18,17]

for i, j, k in zip(users, marks, age):
    print(i, "-", j, "-", k)

students = {
    "amit":23,
    "summit":24,
    "raj":23,
    "ajay":24,
    "sujay":23
}

bonus = any(m > 24 for m in marks)
flag = all(m > 20 for m in marks)

print("Bonus :", bonus)
print("Flag :", flag)