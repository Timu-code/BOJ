import sys

input = sys.stdin.readline

n = int(input())
target = 'UNIST'

dp = [1, 0, 0, 0, 0, 0]

for _ in range(n):
    word = input().rstrip()
    new = dp[:]

    for i in range(5):
        if dp[i] == 0:
            continue

        for j in range(len(word)):
            if i + j < 5 and word[j] == target[i + j]:
                new[i + j + 1] = (new[i + j + 1] + dp[i]) % 1000000007
            else:
                break

    dp = new

print(dp[5])