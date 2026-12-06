import sys, time, copy
sys.path.append("../utils.py")
from utils import *
# with open ('06test.txt', 'r') as casefile:
#     lines = casefile.read().splitlines()
with open ('06full.txt', 'r') as casefile:
    lines = casefile.read().splitlines()
startTime = time.time()
count = 0

connections = {}

i = 0
while i < len(lines):
    lines[i] = lines[i].split('-')
    lines[i][1] = lines[i][1].split(',')

    connections[lines[i][0]] = lines[i][1]
    i += 1

for line in lines:
    for segment in line[1]:
        if segment in connections:
            if not line[0] in connections[segment]:
                connections[segment].append(line[0])
        else:
            connections[segment] = [line[0]]

while len(connections) > 1:

    temp = []
    for connection in connections:
        temp.append(connection)

    for item in temp:
        if len(connections[item]) < 4:
            connections.pop(item)

    for connection in connections:
        i = 0
        while i < len(connections[connection]):
            if connections[connection][i] in connections:
                i += 1
            else:
                connections[connection].pop(i)


for connection in connections:
    count = int(connection)

print(green("count: " + str(count)))
timerstop(startTime)