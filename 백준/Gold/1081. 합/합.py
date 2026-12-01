import sys

input = sys.stdin.readline

l, u = map(int, input().split())

result = 0

for n, s in ((u, 1), (max(l - 1, 0), -1)):
    for i in range(10):
        p = 10 ** i
        c = n // p % 10
        result += s * (n // (p * 10) * 45 * p + c * (c - 1) // 2 * p + c * (n % p + 1))
        
print(result)