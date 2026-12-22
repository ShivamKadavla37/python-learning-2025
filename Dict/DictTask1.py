#marks = {"Samir": 85, "Rahul": 40, "Aman": 72}
#dict
#result = {"Samir": "pass","Rahu"l": "fail", "Aman": "pass"}

marks = {"Samir": 85, "Rahul": 40, "Aman": 72}
result = {}
for name, mark in marks.items():
    if mark > 60:
        result[name] = "pass"
    else:
        result[name] = "fail"
print(result)
