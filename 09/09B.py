import sys, time, copy
sys.path.append("../utils.py")
from utils import *
# with open ('09test.txt', 'r') as casefile:
#     lines = casefile.read().splitlines()
with open ('09full.txt', 'r') as casefile:
    lines = casefile.read().splitlines()
startTime = time.time()
count = 0

sys.setrecursionlimit(20000)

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


def findconnection(row, col, grid):
    temp = [0,0,0,0]
    if row > 0:
        if grid[row - 1][col] in ['F', '7', '|']:
            temp[0] = 1
    if row < height - 1:
        if grid[row + 1][col] in ['L', 'J', '|']:
            temp[3] = 1
    if col > 0:
        if grid[row][col - 1] in ['F', 'L', '-']:
            temp[1] = 1
    if col < width - 1:
        if grid[row][col + 1] in ['7', 'J', '-']:
            temp[2] = 1
    if sum(temp) != 2:
        if row > 0:
            if grid[row - 1][col] in ['.']:
                temp[0] = 1
        if row < height - 1:
            if grid[row + 1][col] in ['.']:
                temp[3] = 1
        if col > 0:
            if grid[row][col - 1] in ['.']:
                temp[1] = 1
        if col < width - 1:
            if grid[row][col + 1] in ['.']:
                temp[2] = 1
    return temp

blank = []
row = 0
while row < height:
    blank.append([])
    col = 0
    while col < width:
        blank[row].append(0)
        col += 1
    row += 1

def betterprint(grid, visited):
    better = []
    row = 0
    while row < height:
        better.append([])
        col = 0
        while col < width:
            char = {'F':'╭—','7':'╮ ','J':'╯ ','L':'╰—','-':'——','|':'│ ','#':'██','.':'░░',0:red('0 '),1:green('1 ')}[grid[row][col]]
            if visited[row][col] == 0:
                char = red(char)
            else:
                char = green(char)
            better[row].append(char)
            col += 1
        row += 1
    printmap(better)
    print()

def travelpath(position, previous, visited, grid):
    print(position)
    y = position[0]
    x = position[1]
    if visited[y][x] == 1:
        for row in visited:
            if 0 in row:
                return False
        return True
    toggled = []
    visited[y][x] = 1
    toggled.append([y, x])
    tile = lines[y][x]
    visited[y][x] = 1
    while tile != '.':
        if tile != '.':
            connection = findconnection(y,x,grid)
            connection[previous] = 0
            if 1 in connection:
                outflow = connection.index(1)
            else:
                for location in toggled:
                    visited[location[0]][location[1]] = 0
                return False
            previous = 3 - outflow
            y += {0:-1,1:0,2:0,3:1}[outflow]
            x += {0:0,1:-1,2:1,3:0}[outflow]
            if visited[y][x] == 1:
                for row in visited:
                    if 0 in row:
                        for location in toggled:
                            visited[location[0]][location[1]] = 0
                        return False
                return True
            visited[y][x] = 1
            toggled.append([y,x])
        tile = lines[y][x]
    
    connection = findconnection(y,x,grid)
    connection[previous] = 0
    i = 0
    while i < 4:
        if connection[i] == 1:
            dy = {0: -1, 1: 0, 2: 0, 3: 1}[i]
            dx = {0: 0, 1: -1, 2: 1, 3: 0}[i]
            temp = [0, 0, 0, 0]
            temp[i] = 1
            temp[previous] = 1
            lines[y][x] = bends[str(temp)]
            if travelpath([y + dy, x + dx], 3 - i, visited.copy(), grid):
                return True
            lines[y][x] = '.'
        i += 1
    for location in toggled:
        visited[location[0]][location[1]] = 0
    return False

initial = []
row = 0
while row < height:
    initial.append([])
    col = 0
    while col < width:
        if lines[row][col] == '#':
            initial[row].append(1)
        else:
            initial[row].append(0)
        col += 1
    row += 1

betterprint(lines, initial)
print()
# travelpath([0,0], 3, initial, lines)
updateconnections()
updatemap()
# betterprint(lines, initial)

row = 0
while row < height:
    col = 0
    while col < width:
        count += scores[lines[row][col]] * (1 + row + (1000 * col))
        col += 1
    row += 1

print(green("count: " + str(count)))
timerstop(startTime)