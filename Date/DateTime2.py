import time
from datetime import datetime
from datetime import time as tm

print("start")
# time.sleep(3)
print("stop")

start = time.time()   # current timestamp in seconds

for i in range(1000000000):
    pass

end = time.time()

print(end - start)

# while True:
#     print(time.strftime("%H:%M:%S"))
# time.sleep(1)