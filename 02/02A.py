import sys, time, copy
sys.path.append("../utils.py")
from utils import *
with open ('02test.txt', 'r') as casefile:
    lines = list(casefile.read())
# with open ('02full.txt', 'r') as casefile:
#     list(casefile.read())
startTime = time.time()
count = 0




print(green("count: " + str(count)))
timerstop(startTime)