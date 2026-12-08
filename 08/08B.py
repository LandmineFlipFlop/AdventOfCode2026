import sys, time, copy
sys.path.append("../utils.py")
from utils import *
# with open ('08test.txt', 'r') as casefile:
#     lines = casefile.read().splitlines()
with open ('08full.txt', 'r') as casefile:
    lines = casefile.read().splitlines()
startTime = time.time()
count = 0

seed = lines[0][6:]
start = int(lines[1][16:]) + 100000000000000
length = int(lines[2][17:])

i = 1
tally = len(seed)
code = seed
while tally < length + start:
    tally += i
    if len(code) < 30000000:
        code += (code[(i-1):((2*i)-1)])[::-1]
    i += 1

code = (code[(i - 1):((2*i)-1)])[::-1]

count = code[(start - tally):(start + length - tally)]


print(green("count: " + str(count)))
timerstop(startTime)