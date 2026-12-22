# #create 4 functions call 1 sec gap between each function call and store function name and time in file

import time
def func1():
    print("Function 1 called")
    with open("function_calls.txt", "a") as f:
        f.write(f"func1 called at {time.strftime('%H:%M:%S')}\n")
def func2():
    print("Function 2 called")
    with open("function_calls.txt", "a") as f:
        f.write(f"func2 called at {time.strftime('%H:%M:%S')}\n")
def func3():
    print("Function 3 called")
    with open("function_calls.txt", "a") as f:
        f.write(f"func3 called at {time.strftime('%H:%M:%S')}\n")
def func4():
    print("Function 4 called")
    with open("function_calls.txt", "a") as f:
        f.write(f"func4 called at {time.strftime('%H:%M:%S')}\n")
func1()
time.sleep(1)
func2()
time.sleep(1)
func3()
time.sleep(1)
func4()


# import time

# def func(name):
#     print(f"{name} called")

#     with open("function.txt", "a") as f:
#         f.write(f"{name} called at {time.strftime('%H:%M:%S')}\n")

# functions = ["func1", "func2", "func3", "func4"]

# for i in functions:
#     func(i)
#     time.sleep(1)