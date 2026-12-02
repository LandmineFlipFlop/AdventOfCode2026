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

def chooseline(lines, i):
    k = i
    while True:
        if waypoints[k] in lines:
            return waypoints[k]
        else:
            k = (k - 1) % len(waypoints)

i = 0
j = 0
line = ''
while len(lines) > 0:
    line = chooseline(lines, i)
    lines.remove(line)

    next = False
    first = True
    while not next:
        if waypoints[i] == line and not first:
            next = True
        else:
            count += 1
            i = (i + 1) % len(waypoints)
        first = False
    j += 1

print(green("count: " + str(count)))
timerstop(startTime)