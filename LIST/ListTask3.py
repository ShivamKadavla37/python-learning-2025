#find duplicate elements
#["yellow", "white"]
#find no of duplicate elements

colors = ["red", "blue", "green","green", "yellow", "black","black", "white","white"]
duplicate = []
for color in colors:
    if colors.count(color) > 1 and color not in duplicate:
        duplicate.append(color)       
print(duplicate)
print("Number of duplicate elements:", len(duplicate))