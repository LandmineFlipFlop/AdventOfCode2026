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

def checksquare(x,y,length):
    if tmap[x + length][y] == '.':
        return False
    if tmap[x][y + length] == '.':
        return False
    if tmap[x + length][y + length] == '.':
        return False
    return True

row = 0
while row < len(tmap) - 1:
    col = 0
    while col < len(tmap[row]) - 1:
        if tmap[row][col] == '#':
            bounds = min(len(tmap) - row, len(tmap[row]) - col)
            i = 1
            while i < bounds:
                if checksquare(row,col,i):
                    count += 1
                i += 1
        col += 1
    row += 1

print(green("count: " + str(count)))
timerstop(startTime)