import sys
from math import factorial

input = sys.stdin.readline

n, R, G, B = map(int, open(0).read().split())

dp = {(0, 0, 0): 1}
for k in range(1, n + 1):
    opts = [((k, 0, 0), 1), ((0, k, 0), 1), ((0, 0, k), 1)]
    
    if k % 2 == 0:
        h = k // 2
        w = factorial(k) // factorial(h) ** 2
        opts += [((h, h, 0), w), ((h, 0, h), w), ((0, h, h), w)]
        
    if k % 3 == 0:
        t = k // 3
        opts.append(((t, t, t), factorial(k) // factorial(t) ** 3))

    new = {}
    for (r, g, b), v in dp.items():
        for (dr, dg, db), w in opts:
            key = (r + dr, g + dg, b + db)
            if key[0] <= R and key[1] <= G and key[2] <= B:
                new[key] = new.get(key, 0) + v * w
    dp = new

print(sum(dp.values()))