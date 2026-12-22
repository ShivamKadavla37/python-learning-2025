#data = {"a": 1, "b": 2, "c": 3}
#data ={1:"a", 2: "b", 3:"c"}

#data = {"name": "samir", "city": "ahmedabad"}
#{"NAME": "samir", "CITY": "ahmedabad"}

#remove Negative Values
#data = {"a": 10, "b": -5, "c": 20, "d": -2}

# data = {"a": 1, "b": 2, "c": 3}
# nwData1() = {}
# for key,value in data.items():
#     nwData1[key.upper()] = value
# print(nwData1)


data1 = {"name": "samir", "city": "ahmedabad"}
newData2 = {key.upper(): value for key, value in data1.items()}
print(newData2)

data2 = {"a": 10, "b": -5, "c": 20, "d": -2}
newData3 = {key: value for key, value in data2.items() if value >= 0}
print(newData3)
