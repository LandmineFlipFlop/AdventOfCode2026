import sys, time, copy
sys.path.append("../utils.py")
from utils import *
# with open ('05test.txt', 'r') as casefile:
#     lines = casefile.read().split('] [')
with open ('05full.txt', 'r') as casefile:
    lines = casefile.read().split('] [')
startTime = time.time()
count = 0

lines[0] = lines[0][1:]
lines[len(lines)-1] = lines[len(lines)-1][:-1]

sys.setrecursionlimit(5000)

def octal(decimal):
    converted = ''
    temp = int(decimal)
    while temp != 0:
        converted = str(temp % 8) + converted
        temp = math.trunc(temp / 8)
    if converted == '':
        converted = '0'
    return int(converted)

outcomes = []

def buttonpress(action, current, depth):
    result = int(current)

    if action == 'bksp':
        if current != 0:
            result = str(result)[:-1]
        if result == '':
            result = 0
        else:
            result = int(result)

    elif action == 'oct':
        result = octal(str(current))

    elif action[0] == '*':
        result = result * int(action[1:])

    elif action[0] == '/':
        result = math.trunc(result / int(action[1:]))

    elif '->' in action:
        split = action.split('->')
        result = ''
        for digit in str(current):
            if digit == split[0]:
                result += split[1]
            else:
                result += digit

        result = int(result)

    else:
        result = int(str(result) + action)

    if result > 9999:
        return
    if result in outcomes:
        return
    outcomes.append(result)
    if result == current and depth != 0:
        return

    j = 0
    while j < len(lines):
        buttonpress(lines[j], result, depth + 1)
        j += 1

    return


i = 0
while i < len(lines):
    buttonpress('bksp', 0, 0)
    i += 1

for outcome in outcomes:
    count += outcome



print(green("count: " + str(count)))
timerstop(startTime)