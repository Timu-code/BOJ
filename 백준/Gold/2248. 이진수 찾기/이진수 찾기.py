import sys

input = sys.stdin.readline

n, l, i = map(int, input().split())

d = [[1] * (l + 1) for _ in range(n + 1)]

for a in range(1, n + 1):
    for b in range(1, l + 1):
        d[a][b] = d[a - 1][b] + d[a - 1][b - 1]

result = ''
for p in range(n - 1, -1, -1):
    if i <= d[p][l]:
        result += '0'
    else:
        i -= d[p][l]
        result += '1'
        l -= 1

print(result)