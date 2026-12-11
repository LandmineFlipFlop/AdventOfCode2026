import sys, time, copy
sys.path.append("../utils.py")
from utils import *
# with open ('11test.txt', 'r') as casefile:
#     lines = casefile.read().splitlines()
with open ('11full.txt', 'r') as casefile:
    lines = casefile.read().splitlines()
startTime = time.time()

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


def runnumbers(n):
    number = n + 0
    for line in lines:
        if len(line) > 1:
            if (line[1][0] == '<' and number < line[1][1]) or (line[1][0] == '>' and number > line[1][1]):
                if line[0][0] == '+':
                    number += line[0][1]
                else:
                    number = line[0][1] - number
        else:
            if line[0][0] == '+':
                number += line[0][1]
            else:
                number = line[0][1] - number
    if number == 2026:
        return 1
    return 0

# j = 57000000
# count = 101410880
j = 0
count = 0
while True:
    count += runnumbers(j)
    j = 1 - j
    count += runnumbers(j)
    j = -j
    if j % 1000000 == 0:
        print(j, '-',  green(count))


print(green("count: " + str(count)))
timerstop(startTime)