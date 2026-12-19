import heapq

n = int(input())
h = list(map(int, input().split()))
heapq.heapify(h)

for _ in range(n - 1):
    for x in map(int, input().split()):
        if x > h[0]:
            heapq.heapreplace(h, x)

print(h[0])