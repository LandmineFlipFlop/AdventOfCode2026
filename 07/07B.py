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

        lines.append(['to', lines[i][3], [-lines[i][2][0], -lines[i][2][1]], lines[i][1]])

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

def getlocation(ID, visited):
    if ID in confirmed:
        return confirmed[ID]
    if not ID in locations or ID in visited:
        return 'NaN'
    answer = []
    for combo in locations[ID]:
        if combo[0] == 'at':
            answer = combo[1]
            # print('at:  ' + ID + ' - ' + str(answer))

        elif combo[0] == 'from' or combo[0] == 'to':
            answer = getlocation(combo[2],visited + [ID])
            if answer != 'NaN':
                # print('from:  ' + ID + ' - ' + str(answer))
                answer[0] += combo[1][0]
                answer[1] += combo[1][1]

        elif combo[0] == 'between':
            answer = getlocation(combo[1][0],visited + [ID])
            temp = getlocation(combo[1][1],visited + [ID])
            if answer != 'NaN' and temp != 'NaN':
                # print('between:  ' + ID + ' - ' + str(answer) + ', ' + str(temp))
                answer[0] = int((answer[0] + temp[0]) * 0.5)
                answer[1] = int((answer[1] + temp[1]) * 0.5)
            else:
                answer = 'NaN'

        elif combo[0] == 'away':
            answer = getlocation(combo[1][0],visited + [ID])
            temp = getlocation(combo[1][1],visited + [ID])
            if answer != 'NaN' and temp != 'NaN':
                # print('away:  ' + ID + ' - ' + str(answer) + ', ' + str(temp))
                answer[0] = (2 * answer[0]) - temp[0]
                answer[1] = (2 * answer[1]) - temp[1]
            else:
                answer = 'NaN'

        if answer != 'NaN':
            # print(ID + ':  ' + green(answer))
            confirmed[ID] = answer
            return answer

    return 'NaN'

count = getlocation('E', [])


if count != 'NaN':
    print(green('count:  ' + str(count[0]) + ',' + str(count[1]) ))
timerstop(startTime)