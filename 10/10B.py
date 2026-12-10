import sys, time, copy
sys.path.append("../utils.py")
from utils import *
with open ('10test.txt', 'r') as casefile:
    lines = casefile.read().splitlines()
# with open ('10full.txt', 'r') as casefile:
#     lines = casefile.read().splitlines()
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

def movebot(group, dy, dx):
    temp = []
    for bot in group:
        if regions[bot[0]][bot[1] + dy][bot[2] + dx] == '#':
            temp += [bot[0], bot[1], bot[2]]
        else:
            temp += [bot[0], bot[1] + dy, bot[2] + dx]
    return temp

def checksheltered(group):
    for bot in group:
        if regions[bot[0]][bot[1]][bot[2]] != 'S':
            return False
    return True

def pathfind(group, previous, depth):
    pass

for group in robots:
    print(group)
    board = group[0][0]
    lastregion = board
    lengths = []
    pathfind(group, 0, 0)

# count *= sum(lengths)


print(green("count: " + str(count)))
timerstop(startTime)