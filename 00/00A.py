import sys, time, copy
sys.path.append("../utils.py")
from utils import *
with open ('00test.txt', 'r') as casefile:
    lines = casefile.read().splitlines()
# with open ('00full.txt', 'r') as casefile:
#     lines = casefile.read().splitlines()
startTime = time.time()
count = 0





print(green("count: " + str(count)))
timerstop(startTime)