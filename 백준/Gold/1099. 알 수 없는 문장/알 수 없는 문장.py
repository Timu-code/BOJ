import sys

input = sys.stdin.readline

s = input().rstrip()
n = int(input())
words = [input().strip() for _ in range(n)]

dp = [10**9] * (len(s) + 1)
dp[0] = 0

for i in range(len(s)):
    if dp[i] == 10**9:
        continue
    
    for w in words:
        part = s[i:i+len(w)]
        
        if sorted(part) == sorted(w):
            cost = 0
            
            for a, b in zip(part, w):
                if a != b:
                    cost += 1
                    
            j = i + len(w)
            dp[j] = min(dp[j], dp[i] + cost)

print(dp[len(s)] if dp[len(s)] != 10**9 else -1)