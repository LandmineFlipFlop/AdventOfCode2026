import sys, time, copy
sys.path.append("../utils.py")
from utils import *
# with open ('06test.txt', 'r') as casefile:
#     lines = casefile.read().splitlines()
with open ('06full.txt', 'r') as casefile:
    lines = casefile.read().splitlines()
startTime = time.time()
count = [0,0]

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
    layer = 0
    while layer < len(grid):
        cell = 0
        while cell < len(grid):
            if grid[layer][cell] == '8':
                pass
            if grid[layer][cell] != '':
                if layer < len(grid) - 1:
                    if grid[layer + 1][cell] in connections[grid[layer][cell]]:
                        connections[grid[layer][cell]].remove(grid[layer + 1][cell])
                if 0 < layer:
                    if grid[layer - 1][cell] in connections[grid[layer][cell]]:
                        connections[grid[layer][cell]].remove(grid[layer - 1][cell])
                if cell < len(grid) - 1:
                    if grid[layer][cell + 1] in connections[grid[layer][cell]]:
                        connections[grid[layer][cell]].remove(grid[layer][cell + 1])
                if 0 < cell:
                    if grid[layer][cell - 1] in connections[grid[layer][cell]]:
                        connections[grid[layer][cell]].remove(grid[layer][cell - 1])
            cell += 1
        layer += 1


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

A = []
B = []
C = []
D = []
row = 0
while row < len(grid):
    if '1' in grid[row]:
        A = [row,grid[row].index('1')]
        print('1: ' + str(A[0]) + ', ' + str(A[1]) )
    if '2' in grid[row]:
        B = [row,grid[row].index('2')]
        print('2: ' + str(B[0]) + ', ' + str(B[1]) )
    if '3' in grid[row]:
        C = [row,grid[row].index('3')]
        print('3: ' + str(C[0]) + ', ' + str(C[1]) )
    if '2026' in grid[row]:
        D = [row,grid[row].index('2026')]
        print('2026: ' + str(D[0]) + ', ' + str(D[1]) )
    row += 1

if abs(A[0] - B[0]) == 18:
    if A[0] > B[0]:
        count[0] = 47 - A[0] + D[0]
    else:
        count[0] = 47 + A[0] - D[0]
    if A[1] < B[1]:
        count[1] = 30 - A[1] + D[1]
    else:
        count[1] = 30 + A[1] - D[1]
else:
    if A[0] < B[0]:
        count[1] = 30 - A[0] + D[0]
    else:
        count[1] = 30 + A[0] - D[0]
    if A[1] > B[1]:
        count[0] = 47 - A[1] + D[1]
    else:
        count[0] = 47 + A[1] - D[1]


print(green("count:  " + str(count[0]) + "," + str(count[1]) ))
timerstop(startTime)