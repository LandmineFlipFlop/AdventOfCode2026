import sys, time, copy
sys.path.append("../useful_functions.py")
from useful_functions import *
with open ('input-test.txt', 'r') as casefile:
    lines = casefile.read().splitlines()
# with open ('input-full.txt', 'r') as casefile:
#     lines = casefile.read().splitlines()
startTime = time.time()
count = 0





print(green("count: " + str(count)))
timerstop(startTime)