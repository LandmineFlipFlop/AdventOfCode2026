import sys, time, copy
sys.path.append("../utils.py")
from utils import *
# with open ('06test.txt', 'r') as casefile:
#     lines = casefile.read().splitlines()
with open ('06full.txt', 'r') as casefile:
    lines = casefile.read().splitlines()
startTime = time.time()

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

grid = []
row = 0
while row < int(math.sqrt(len(connections))):
    grid.append([])
    col = 0
    while col < int(math.sqrt(len(connections))):
        grid[row].append('')
        col += 1
    row += 1

grid[0][0] = corners[0]
grid[0][1] = connections[corners[0]][0]
grid[1][0] = connections[corners[0]][1]

def removeplaced():
    for layer in grid:
        for cell in layer:
            if cell != '':
                for layer2 in grid:
                    for cell2 in layer2:
                        if cell2 in connections[cell]:
                            connections[cell].remove(cell2)


def sharedconnection(connect1, connect2):
    result = list(set(connections[connect1]) & set(connections[connect2]))
    if result == []:
        return ''
    else:
        return result[0]

removeplaced()

temp = True
while temp:
    temp = False
    row = 0
    while row < len(grid):
        removeplaced()
        col = 0
        while col < len(grid):

            if grid[row][col] == '':
                temp = True
            else:
                if len(connections[grid[row][col]]) == 1:
                    if col + 1 < len(grid):
                        if grid[row][col + 1] == '':
                            grid[row][col + 1] = connections[grid[row][col]][0]
                        else:
                            grid[row + 1][col] = connections[grid[row][col]][0]
                    else:
                        grid[row + 1][col] = connections[grid[row][col]][0]
            if row > 0 and col > 0 and grid[row][col] == '':
                if grid[row - 1][col] != '' and grid[row][col - 1] != '':
                    grid[row][col] = sharedconnection(grid[row - 1][col], grid[row][col - 1])

            col += 1
        row += 1


result = {1:[], 2:[], 3:[], 2026:[]}

row = 0
while row < len(grid):
    if '1' in grid[row]:
        print('1: ' + str(row) + ', ' + str(grid[row].index('1')) )
    if '2' in grid[row]:
        print('2: ' + str(row) + ', ' + str(grid[row].index('2')) )
    if '3' in grid[row]:
        print('3: ' + str(row) + ', ' + str(grid[row].index('3')) )
    if '2026' in grid[row]:
        print('2026: ' + str(row) + ', ' + str(grid[row].index('2026')) )
    row += 1


print(green("DIY math for the answer  :3"))
timerstop(startTime)