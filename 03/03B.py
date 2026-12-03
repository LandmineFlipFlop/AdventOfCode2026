import sys, time, copy
sys.path.append("../utils.py")
from utils import *
# with open ('03test.txt', 'r') as casefile:
#     tmap = casefile.read().splitlines()
with open ('03full.txt', 'r') as casefile:
    tmap = casefile.read().splitlines()
startTime = time.time()
count = 0

i = 0
while i < len(tmap):
    tmap[i] = list(tmap[i])
    i += 1

def checksquare(x,y,length, rotation):
    if outofbounds([x + length, y + rotation], [len(tmap),len(tmap[0])]):
        return False
    elif tmap[x + length][y + rotation] == '.':
        return False
    if outofbounds([x + length + rotation, y + rotation - length], [len(tmap),len(tmap[0])]):
        return False
    elif tmap[x + length + rotation][y + rotation - length] == '.':
        return False
    if outofbounds([x + rotation, y - length], [len(tmap),len(tmap[0])]):
        return False
    elif tmap[x + rotation][y - length] == '.':
        return False
    return True

row = 0
while row < len(tmap):
    col = 0
    while col < len(tmap[row]):
        if tmap[row][col] == '#':
            bounds = len(tmap) - row
            i = 1
            while i < bounds:
                j = 0
                while j < len(tmap):
                    if checksquare(row,col,i, j):
                        count += 1
                    j += 1
                i += 1
        col += 1
    row += 1

print(green("count: " + str(count)))
timerstop(startTime)