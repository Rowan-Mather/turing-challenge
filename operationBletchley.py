'''
def powerset(s):
    x = len(s)
    masks = [1 << i for i in range(x)]
    for i in range(1 << x):
        yield [ss for mask, ss in zip(masks, s) if i & mask]

allCombs = list(powerset([2,3,4,5,6,7,8]))
allSums = []
for i in range(len(allCombs)):
    allSums.append(sum(allCombs[i]))
print(allCombs)

while (True):
    summy = int(input())
    for j in range(len(allSums)):
        if allSums[j] == summy:
            print(allCombs[j])
'''

from turtle import *

s = 10
for i in range(32):
    dot()
    sety(ycor()+2*s)
    setx(xcor()+4*s)

    sety(ycor()-5*s)
    setx(xcor()-16*s)

    sety(ycor()+3*s)
    setx(xcor()+2*s)

    setx(xcor()+12*s)
    sety(ycor()+2*s)

    sety(xcor()-1*s)

'''
import re
x = input().split("\n")
for i in range(len(x)):
    if re.match("[bdilmnopqsuwxz]*$",x[i]):
        print(x[i])
'''
