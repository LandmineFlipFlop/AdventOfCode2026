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
shelters = []
region = 0
while region < len(regions):
    row = 0
    while row < len(regions[region]):
        col = 0
        while col < len(regions[region][0]):
            tile = regions[region][row][col]
            if tile == '@':
                robots.append([region, row, col])
            if tile == 'S':
                shelters.append([region, row, col])
            col += 1
        row += 1
    region += 1

# def betterprint(grid):
#     better = []
#     row = 0
#     while row < len(grid):
#         better.append([])
#         col = 0
#         while col < len(grid[0]):
#             char = {'#':yellow('██'),'.':'  ','@':blue("<>"),'S':green("()")}[grid[row][col]]
#             better[row].append(char)
#             col += 1
#         row += 1
#     printmap(better)
#     print()

# for region in regions:
#     betterprint(region)

lengths = []

def pathfind(board, y, x, previous, depth):
    tile = regions[board][y][x]
    if tile == 'S':
        lengths.append(depth)
        return True
    elif tile == '#':
        return False
    i = 0
    while i < 4:
        if i != previous:
            dy = {0:-1,1:0,2:0,3:1}[i]
            dx = {0:0,1:-1,2:1,3:0}[i]
            if pathfind(board, y + dy, x + dx, 3 - i, depth + 1):
                return True
        i += 1
    return False

lastregion = robots[0][0]
for robot in robots:
    board = robot[0]
    y = robot[1]
    x = robot[2]
    if board != lastregion:
        lastregion = board
        count *= sum(lengths)
        lengths = []
    pathfind(board, y, x, 0, 0)

count *= sum(lengths)


print(green("count: " + str(count)))
timerstop(startTime)