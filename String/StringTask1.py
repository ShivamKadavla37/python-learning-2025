#input enter name in small -- > capital name without using upper function

name = input("please enter your name in small letters: ")
capital_name = ''
Lower_name = ''
i = 0
while i < len(name):
    char = name[i]
    if 'a' <= char <= 'z':
        capital_char = chr(ord(char) - 32)
        capital_name += capital_char
    elif 'A' <= char <= 'Z':
        lower_char = chr(ord(char) + 32)
        Lower_name += lower_char
    i += 1
print("Capital Name:", capital_name)
print("Lower Name:", Lower_name)


        
  
