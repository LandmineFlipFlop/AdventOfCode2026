import sys, time, copy
sys.path.append("../utils.py")
from utils import *
# with open ('11test.txt', 'r') as casefile:
#     lines = casefile.read().splitlines()
with open ('11full.txt', 'r') as casefile:
    lines = casefile.read().splitlines()
startTime = time.time()
count = 2026

i = 0
while i < len(lines):
    lines[i] = [lines[i][6:]]
    if 'if' in lines[i][0]:
        if '<' in lines[i][0]:
            lines[i] = [lines[i][0].split(' if acc < ')[0], ['<', int(lines[i][0].split(' if acc < ')[1]) ]]
        else:
            lines[i] = [lines[i][0].split(' if acc > ')[0], ['>', int(lines[i][0].split(' if acc > ')[1]) ]]
    if '+' in lines[i][0]:
        lines[i][0] = ['+', int(lines[i][0].split('acc + ')[1]) ]
    else:
        lines[i][0] = ['-', int(lines[i][0].split(' - acc')[0]) ]
    i += 1

for line in lines:
    if len(line) > 1:
        if (line[1][0] == '<' and count < line[1][1]) or (line[1][0] == '>' and count > line[1][1]):
            if line[0][0] == '+':
                count += line[0][1]
            else:
                count = line[0][1] - count
    else:
        if line[0][0] == '+':
            count += line[0][1]
        else:
            count = line[0][1] - count

print(green("count: " + str(count)))
timerstop(startTime)