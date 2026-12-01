import sys, time, copy
sys.path.append("../utils.py")
from utils import *
# with open ('01test.txt', 'r') as casefile:
#     lines = casefile.read().splitlines()
with open ('01full.txt', 'r') as casefile:
    lines = casefile.read().splitlines()
startTime = time.time()
count = 1
IDs = {}

for item in lines:
    if item in IDs:
        IDs[item] += 1
    else:
        IDs[item] = 1

i = 0
while i < 3:
    temp = 0
    for entry in IDs:
        if temp == 0:
            temp = entry
        if IDs[entry] > IDs[temp]:
            temp = entry
    count *= int(temp)
    IDs.pop(temp)
    i += 1

print(green("count: " + str(count)))
timerstop(startTime)