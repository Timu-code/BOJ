import sys

input = sys.stdin.readline

t, m, n = map(int, input().split())

array = []

for _ in range(t):
    s = input().rstrip().split()
    
    for x in s[1:]:
        if x != '-1':
            array.append((int(x), s[0]))
            
array.sort()

K = len(array)
i = 0

while i < K and array[i][0] < m:
    i += 1
    
i %= K

print(array[(i + n - 1) % K][1])