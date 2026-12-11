import sys, time, copy
sys.path.append("../utils.py")
from utils import *
# with open ('10test.txt', 'r') as casefile:
#     lines = casefile.read().splitlines()
with open ('10full.txt', 'r') as casefile:
    lines = casefile.read().splitlines()
startTime = time.time()
count = 1

regions = [[]]
for line in lines:
    if line == '':
        regions.append([])
    else:
        regions[len(regions) - 1].append(list(line))

robots = []
region = 0
while region < len(regions):
    robots.append([])
    row = 0
    while row < len(regions[region]):
        col = 0
        while col < len(regions[region][0]):
            tile = regions[region][row][col]
            if tile == '@':
                robots[region].append([region, row, col])
            col += 1
        row += 1
    region += 1

lengths = []

def movebots(current, dy, dx):
    temp = []
    for bot in current:
        if regions[bot[0]][bot[1] + dy][bot[2] + dx] == '#':
            temp.append([bot[0], bot[1], bot[2]])
        else:
            temp.append([bot[0], bot[1] + dy, bot[2] + dx])
    return temp

def checksheltered(current):
    for bot in current:
        if regions[bot[0]][bot[1]][bot[2]] != 'S':
            return False
    return True

def getdirections(current):
    temp = [0, 0, 0, 0]
    for bot in current:
        if regions[bot[0]][bot[1] - 1][bot[2]] != '#':
            temp[0] = 1
        if regions[bot[0]][bot[1] + 1][bot[2]] != '#':
            temp[3] = 1
        if regions[bot[0]][bot[1]][bot[2] - 1] != '#':
            temp[1] = 1
        if regions[bot[0]][bot[1]][bot[2] + 1] != '#':
            temp[2] = 1
    return temp

recorded = []

def pathfind(groups, depth):
    print(yellow(depth))
    newgroups = []
    for group in groups:
        new = []
        if not group in recorded:
            recorded.append(group)
            directions = getdirections(group)
            i = 0
            while i < 4:
                if directions[i] == 1:
                    dy = {0: -1, 1: 0, 2: 0, 3: 1}[i]
                    dx = {0: 0, 1: -1, 2: 1, 3: 0}[i]
                    new = movebots(group, dy, dx)
                    if checksheltered(new):
                        return depth
                    newgroups.append(new)
                i += 1
    if newgroups == []:
        return False
    return pathfind(newgroups, depth + 1)


for group in robots:
    board = group[0][0]
    lastregion = board
    lengths = []
    recorded = []
    count *= pathfind([group], 1)
    print(green(count))


print(green("count: " + str(count)))
timerstop(startTime)