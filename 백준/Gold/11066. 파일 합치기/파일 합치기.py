import sys

input = sys.stdin.readline

for _ in range(int(input())):
    K = int(input())
    sizes = list(map(int, input().split()))

    prefix = [0] * (K + 1)
    for i in range(K):
        prefix[i + 1] = prefix[i] + sizes[i]

    dp = [[0] * (K + 2) for _ in range(K + 2)]
    opt = [[0] * (K + 2) for _ in range(K + 2)]
    
    for i in range(1, K + 1):
        opt[i][i] = i

    for length in range(2, K + 1):
        for i in range(1, K - length + 2):
            j = i + length - 1
            best, best_k = float('inf'), i
            
            for k in range(opt[i][j - 1], min(opt[i + 1][j], j - 1) + 1):
                cost = dp[i][k] + dp[k + 1][j]
                
                if cost < best:
                    best, best_k = cost, k
                    
            dp[i][j] = best + prefix[j] - prefix[i - 1]
            opt[i][j] = best_k

    print(dp[1][K])