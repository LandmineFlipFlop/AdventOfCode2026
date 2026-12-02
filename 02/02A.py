import sys, time, copy
sys.path.append("../utils.py")
from utils import *
# with open ('02test.txt', 'r') as casefile:
#     lines = list(casefile.read())
with open ('02full.txt', 'r') as casefile:
    lines = list(casefile.read())
startTime = time.time()
count = 0

waypoints = ['r','o','y','g','b','v']

i = 0
for line in lines:
    next = False
    first = True
    while not next:
        if waypoints[i] == line and not first:
            next = True
        else:
            count += 1
            i = (i + 1) % len(waypoints)
        first = False


print(green("count: " + str(count)))
timerstop(startTime)