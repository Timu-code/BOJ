import sys

input = sys.stdin.readline

n = input().rstrip()

half = ''
middle = ''
odd = 0

for c in sorted(set(n)):
    count = n.count(c)
    half += c * (count // 2)
    if count % 2 == 1:
        middle = c
        odd += 1

if odd > 1:
    print('I\'m Sorry Hansoo')
else:
    print(half + middle + half[::-1])