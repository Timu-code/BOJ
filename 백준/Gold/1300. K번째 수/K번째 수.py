import sys

input = sys.stdin.readline

n = int(input())
k = int(input())

l, r = 1, k
while l < r:
    mid = (l + r) // 2

    count = 0
    for i in range(1, n + 1):
        count += min(mid // i, n)

    if count >= k:
        r = mid
    else:
        l = mid + 1

print(l)