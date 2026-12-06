import sys

ipnut = sys.stdin.readline

n = int(input())
k = int(input())

dp = [[0] * (k + 1) for _ in range(n + 1)]

for i in range(n + 1):
    dp[i][0] = 1
    
for i in range(1, n + 1):
    for j in range(1, k + 1):
        if i == 1:
            dp[i][j] = 1 if j == 1 else 0
            
        else:
            dp[i][j] = (dp[i - 1][j] + dp[i - 2][j - 1]) % 1000000003


print((dp[n - 1][k] + dp[n - 3][k - 1] if n >= 3 else 0) % 1000000003)