import sys

input = sys.stdin.readline

n, s, m = map(int, input().split())
v = list(map(int, input().split()))

dp = [False] * (m + 1)
dp[s] = True

for x in v:
    nd = [False] * (m + 1)
    for p in range(m + 1):
        if dp[p]:
            if p + x <= m:
                nd[p + x] = True
            if p - x >= 0:
                nd[p - x] = True
    dp = nd

result = -1
for p in range(m, -1, -1):
    if dp[p]:
        result = p
        break

print(result)