#8
'''
from collections import Counter
from itertools import permutations
from math import sqrt
from itertools import count, islice

def is_prime(n):
    return n > 1 and all(n % i for i in islice(count(2), int(sqrt(n)-1)))

def partitions(n, I=1):
    yield (n,)
    for i in range(I, n//2 + 1):
        for p in partitions(n-i, i):
            yield (i,) + p

parts = list(partitions(50))
nonreps = []
for part in parts:
    if len(part) == 6:
        occurs = list(dict(Counter(part)).values())
        filter1 = list(filter(lambda a: a != 1, occurs))
        if len(filter1) <= 0:
            nonreps.append(part)

notes = []
for nums in nonreps:
    if 5 in nums:
        if 10 in nums or 20 in nums:
            notes.append(nums)
    elif 10 in nums and 20 in nums:
        notes.append(nums)

larges = []
for nums in notes:
    if nums[5] > nums[4]+nums[3]:
        larges.append(nums)

primes = []
for nums in larges:
    i = 0
    for value in nums:
        if is_prime(value):
            i+=1
        if i > 3:
            break
    if i == 3:
        primes.append(nums)

sums = []
for nums in primes:
    perms = list(permutations(nums))
    for perm in perms:
        sum1 = sum(perm[0:3])
        sum2 = sum(perm[3:7])
        if sum1 == sum2:
            sums.append(nums)
            print(perm)
            break

print("The two possibilities for the set of numbers are:")
print(sums) #[(1, 5, 7, 8, 10, 19), (2, 3, 7, 8, 10, 20)]

print("The applying all rules to permuations except for the adjacent notes:")
Apos = list(permutations([1, 5, 7, 8, 10, 19]))
Bpos = list(permutations([2, 3, 7, 8, 10, 20]))

possible = []
for perm in Apos:
    if perm[2] == 1 and perm[5] == 19:
        if perm.index(5) < perm.index(7):
            if sum([perm[0],perm[2],perm[4]]) == sum([perm[1],perm[3],perm[5]]):
                possible.append(perm)
for perm in Bpos:
    if perm[2] == 2 and perm[5] == 7:
        if perm.index(2) < perm.index(3):
            if sum([perm[0],perm[2],perm[4]]) == sum([perm[1],perm[3],perm[5]]):
                possible.append(perm)
print(possible)

#solution = 20, 8, 2, 10, 3, 7
'''

#11
dates = '''20210112
20091207
19300821
19701015
18780629
18650128
19830111
19170624
17340224
19030128'''
'''
dates = dates.split("\n")
    
bins = []
for date in dates:
    binary = str(bin(int(date)))[2:]
    bins.append(binary)
    #print(",".join(list(binary)))
    print(binary.replace("0","  ").replace("1","██"))

print("Cruella (de Vil)")
'''

#9
'''
alpha = "abcdefghijklmnopqrstuvwxyz"
for thing in [2, 15, 12, 5, 25, 14]:
    print(alpha[thing-1])
'''
#12
def score(word):
    alpha = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
    total = 0
    for char in word:
        total += alpha.index(char)+1
    return total
        
ANSWERS = ["EUGENIA", "FATHERING", "LANTERN", "CORWEN", "BLOB", "MARGOT", "OVERSEEING", "MINUTE", "BOLEYN", "FJOLNIR", "CRUELLA"]
for answer in ANSWERS:
    cash = score(answer)
    print(answer, cash, cash%50)

            

