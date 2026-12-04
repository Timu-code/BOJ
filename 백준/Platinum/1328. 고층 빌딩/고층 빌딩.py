import sys

input = sys.stdin.readline

n, l, r = map(int, input().split())

dp = [[0] * (n + 1) for _ in range(n + 1)]
dp[1][1] = 1

for i in range(2, n + 1):
    new = [[0] * (n + 1) for _ in range(n + 1)]

    for a in range(1, i + 1):
        for b in range(1, i + 1):
            new[a][b] = (dp[a - 1][b] + dp[a][b - 1] + dp[a][b] * (i - 2)) % 1000000007

    dp = new

print(dp[l][r])