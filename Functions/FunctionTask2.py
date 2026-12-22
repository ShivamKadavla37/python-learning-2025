# pass 3 arguments in args and check all argument must be int only if yes return true else false
def check_int_arguments(*args):
    if len(args) != 3:
        return False
    for arg in args:
        if not isinstance(arg, int):
            return False
    return True

x = check_int_arguments(1, 2, 3)  # True
y = check_int_arguments(1, "2", 3)  # False

print(x)
print(y)