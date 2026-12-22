from CustomException import StringException

#if @not in string give an string exception

def check_string(s):
    if '@' not in s:
        raise StringException("The string does not contain '@' symbol.")
    else:
        print("The string is valid.")
        
try:
    user_input = input("Enter a string: ")
    check_string(user_input)
except StringException as e:
    print(e)