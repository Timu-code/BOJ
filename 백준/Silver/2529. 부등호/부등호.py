import sys
from itertools import permutations

input = sys.stdin.readline

k = int(input())
s = input().rstrip().split()

result = []
for p in permutations('0123456789', k + 1):
    ok = True
    
    for i in range(k):
        if (s[i] == '<' and p[i] > p[i + 1]) or (s[i] == '>' and p[i] < p[i + 1]):
            ok = False
            break
        
    if ok:
        result.append(''.join(p))

print(max(result))
print(min(result))