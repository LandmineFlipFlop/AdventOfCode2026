import sys, time, copy
sys.path.append("../utils.py")
from utils import *
with open ('01test.txt', 'r') as casefile:
    lines = casefile.read().splitlines()
# with open ('01full.txt', 'r') as casefile:
#     lines = casefile.read().splitlines()
startTime = time.time()
count = 0

print(cyan('hello') + darkcyan(' world'))



print(green("count: " + str(count)))
timerstop(startTime)