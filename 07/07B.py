import sys, time, copy
sys.path.append("../utils.py")
from utils import *
with open ('07test.txt', 'r') as casefile:
    lines = casefile.read().splitlines()
# with open ('07full.txt', 'r') as casefile:
#     lines = casefile.read().splitlines()
startTime = time.time()
count = 0



i = 0
while i < len(lines):
    if ' is at ' in lines[i]:
        lines[i] = ['at'] + lines[i].split(' is at ')
        lines[i][2] = lines[i][2].split(',')
        lines[i][2][0] = int(lines[i][2][0])
        lines[i][2][1] = int(lines[i][2][1])

    elif ' is between ' in lines[i]:
        lines[i] = ['between'] + lines[i].split(' is between ')
        lines[i][2] = lines[i][2].split(' and ')

        lines.append(['away', lines[i][2][0], [lines[i][1], lines[i][2][1]]])
        lines.append(['away', lines[i][2][1], [lines[i][1], lines[i][2][0]]])

    elif ' from ' in lines[i]:
        lines[i] = ['from'] + lines[i].split(' is ')
        lines[i] += [lines[i][2].split(' from ')[1]]
        lines[i][2] = lines[i][2].split(' from ')[0].split(',')

        if '+' in lines[i][2][0]:
            lines[i][2][0] = lines[i][2][0][1:]
        lines[i][2][0] = int(lines[i][2][0])
        if '+' in lines[i][2][1]:
            lines[i][2][1] = lines[i][2][1][1:]
        lines[i][2][1] = int(lines[i][2][1])

        lines.append(['to', lines[i][3], [-lines[i][2][0], -lines[i][2][1]], [lines[i][1]]])

    i += 1


locations = {}
confirmed = {}
for line in lines:
    ID = line[1]
    if not ID in locations:
        locations[ID] = line
        locations[ID] = [locations[ID]]
        locations[ID][0].pop(1)
    else:
        temp = line
        temp.pop(1)
        locations[ID] += [temp]

print(locations)

def getlocation(ID): # broken, needs fix
    if ID in confirmed:
        return confirmed[ID]
    if not ID in locations:
        return 'NaN'
    if locations[ID][0] == 'at':
        confirmed[ID] = locations[ID][1]
    elif locations[ID][0] == 'from':
        temp = getlocation(locations[ID][2])
        if temp == 'NaN':
            return 'NaN'
        confirmed[ID] = [temp[0] + locations[ID][1][0], temp[1] + locations[ID][1][1]]
    elif locations[ID][0] == 'between':
        temp1 = getlocation(locations[ID][1][0])
        temp2 = getlocation(locations[ID][1][1])
        if temp1 == 'NaN' or temp2 == 'NaN':
            return 'NaN'
        confirmed[ID] = [int( (temp1[0] + temp2[0]) * 0.5 ), int( (temp1[1] + temp2[1]) * 0.5 )]
    return confirmed[ID]


count = getlocation('X')

# [Y] is a,b from [X]
# [X] is -(a),-(b) from [Y]

# [Z] = 0.5*([X] + [Y])
# [Y] = 2[Z] - [X]
# [X] = 2[Z] - [Y]

print(green('count: ' + str(count)))
timerstop(startTime)