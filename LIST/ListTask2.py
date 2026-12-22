# declare hard code d list for color use pop fuction
# if color is present in list print color found so delete that color from list and print and write blue is deleted and can't update list


colors = ["red", "blue", "green", "yellow", "black","black", "white","orange","purple","pink","brown"]
color_to_check = input("Enter a color to check: ")
if color_to_check in colors:
    colors.remove(color_to_check)
    print(f"{color_to_check} is deleted from the list.")
    print("Updated color list:")
    for color in colors:
        print(color)
else:
    print(f"{color_to_check} not found in the list.")