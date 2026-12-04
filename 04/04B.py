import sys, time, copy
sys.path.append("../utils.py")
from utils import *
# with open ('04test.txt', 'r') as casefile:
#     lines = casefile.read().splitlines()
with open ('04full.txt', 'r') as casefile:
    lines = casefile.read().splitlines()
startTime = time.time()
count = 0

sys.setrecursionlimit(2000)

def findvalid(code, check):
    instruction = []
    instruction += check
    i = 0
    for digit in code:
        if digit == instruction[i] or digit == '?':
            pass
        elif instruction[i] == '?':
            instruction[i] = digit
        else:
            return findvalid(code, check + [ code[len(check)] ]  )
        i = (i + 1) % len(check)
    return len(check)

barcode = ''
for line in lines:
    barcode += line

count += findvalid(barcode, [barcode[0]])


print(green("count: " + str(count)))
timerstop(startTime)