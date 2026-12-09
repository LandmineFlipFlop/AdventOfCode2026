import sys, time, copy
sys.path.append("../utils.py")
from utils import *
with open ('09test.txt', 'r') as casefile:
    lines = casefile.read().splitlines()
# with open ('09full.txt', 'r') as casefile:
#     lines = casefile.read().splitlines()
startTime = time.time()
count = 0

i = 0
while i < len(lines):
    lines[i] = list(lines[i])
    i += 1

height = len(lines)
width = len(lines[0])

connections = []
row = 0
while row < height:
    connections.append([])
    col = 0
    while col < width:
        connections[row].append([0,0,0,0])
        col += 1
    row += 1

bends = {'[0, 0, 1, 1]':'F', '[0, 1, 0, 1]':'7',
         '[1, 0, 1, 0]':'L', '[1, 1, 0, 0]':'J',
         '[1, 0, 0, 1]':'|', '[0, 1, 1, 0]':'-'}

paths = {'F': [0, 0, 1, 1], '7': [0, 1, 0, 1],
         'L': [1, 0, 1, 0], 'J': [1, 1, 0, 0],
         '|': [1, 0, 0, 1], '-': [0, 1, 1, 0], '#': []}

def updateconnections():
    row = 0
    while row < height:
        col = 0
        while col < width:
            connections[row][col] = [0, 0, 0, 0]
            if lines[row][col] == '.':
                if row > 0:
                    if lines[row - 1][col] in ['F', '7', '|']:
                        connections[row][col][0] = 1
                if row < height - 1:
                    if lines[row + 1][col] in ['L', 'J', '|']:
                        connections[row][col][3] = 1
                if col > 0:
                    if lines[row][col - 1] in ['F', 'L', '-']:
                        connections[row][col][1] = 1
                if col < width - 1:
                    if lines[row][col + 1] in ['7', 'J', '-']:
                        connections[row][col][2] = 1
                if sum(connections[row][col]) != 2:
                    if row > 0:
                        if lines[row - 1][col] in ['.']:
                            connections[row][col][0] = 1
                    if row < height - 1:
                        if lines[row + 1][col] in ['.']:
                            connections[row][col][3] = 1
                    if col > 0:
                        if lines[row][col - 1] in ['.']:
                            connections[row][col][1] = 1
                    if col < width - 1:
                        if lines[row][col + 1] in ['.']:
                            connections[row][col][2] = 1
            else:
                connections[row][col] = paths[lines[row][col]]
            col += 1
        row += 1

def updatemap():
    setted = False
    row = 0
    while row < height:
        col = 0
        while col < width:
            if lines[row][col] == '.':
                if sum(connections[row][col]) == 2:
                    lines[row][col] = bends[str(connections[row][col])]
                    setted = True
            col += 1
        row += 1
    return setted

proceed = True
while proceed:
    updateconnections()
    proceed = updatemap()

scores = {'|': 2, '-': 3, 'F': 5, '7': 7, 'L': 11, 'J': 13, '.': 0, '#': 0}

row = 0
while row < height:
    col = 0
    while col < width:
        count += scores[lines[row][col]] * (1 + row + (1000 * col))
        col += 1
    row += 1

print(connections)
printmap(lines)

def travelpath(position, previous, depth):
    y = position[0]
    x = position[1]
    connection = connections[y][x] + []
    tile = lines[y][x]
    connection[previous] = 0

    if y == 0 and x == 0 and depth > 0:
        for row in lines:
            if '.' in row:
                return False
        return True

    i = 0
    while i < 4:
        if connection[i] == 1:
            temp = [0, 0, 0, 0]
            temp[i] = 1
            temp[previous] = 1
            dy = y + {0:-1,1:0,2:0,3:1}[i]
            dx = x + {0:0,1:-1,2:1,3:0}[i]
            if connections[dy][dx][3 - i] == 1:
                lines[y][x] = bends[str(temp)]
                updateconnections()
                if travelpath([dy, dx], 3 - i, depth + 1):
                    return True
        i += 1

    lines[y][x] = tile
    updateconnections()
    return False


travelpath([0,0], 3, 0)

print(green("count: " + str(count)))
timerstop(startTime)