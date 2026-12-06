import sys, time, copy
sys.path.append("../utils.py")
from utils import *
with open ('06test.txt', 'r') as casefile:
    lines = casefile.read().splitlines()
# with open ('06full.txt', 'r') as casefile:
#     lines = casefile.read().splitlines()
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

corners = []
for connection in connections:
    if len(connections[connection]) < 3:
        corners.append(connection)


print(connections)

print(green("count: " + str(count)))
timerstop(startTime)