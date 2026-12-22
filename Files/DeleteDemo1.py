#delete file operation

import os
# os.remove("demo1.txt")
# print("deleted..")

#print(os.path.exists("th.txt"))
if os.path.exists("Files/user.txt"):
    os.remove("Files/user.txt")
    print("file deleted..")
else:
    print("file not found to delete..")    