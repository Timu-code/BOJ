import sys

input = sys.stdin.readline

n = int(input())
blocks = list(map(int, input().split()))

total = sum(blocks)
dp = [-500001] * (total * 2 + 1)
dp[0] = 0

for h in blocks:
    new = dp[:]
    
    for d in range(total // 2 + 1):
        if dp[d] < 0:
            continue
        
        new[d+h] = max(new[d+h], dp[d])
        new[abs(d-h)] = max(new[abs(d-h)], dp[d] + min(d, h))
        
    dp = new

print(dp[0] if dp[0] > 0 else -1)