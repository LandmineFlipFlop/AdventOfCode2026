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
start = int(lines[1][16:])
length = int(lines[2][17:])

i = 1
code = seed
while len(code) + i < length + start:
    code += (code[:i])[::-1]
    code = code[1:]
    i += 1

count = code[(start - i):(start - i + length)]


print(green("count: " + str(count)))
timerstop(startTime)