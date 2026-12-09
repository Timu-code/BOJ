import sys

input = sys.stdin.readline

n, m, k = map(int, input().split())
array = [list(map(int, input().split())) for _ in range(n)]
land = [[5] * n for _ in range(n)]
trees = [[[] for _ in range(n)] for _ in range(n)]

for _ in range(m):
    x, y, z = map(int, input().split())
    trees[x - 1][y - 1].append(z)

for _ in range(k):
    for r in range(n):
        for c in range(n):
            alive = []
            dead = 0
            
            for age in sorted(trees[r][c]):
                if land[r][c] >= age:
                    land[r][c] -= age
                    alive.append(age + 1)
                    
                else:
                    dead += age // 2
                    
            land[r][c] += dead
            trees[r][c] = alive

    for r in range(n):
        for c in range(n):
            for age in trees[r][c]:
                if age % 5:
                    continue
                
                for dr in (-1, 0, 1):
                    for dc in (-1, 0, 1):
                        nr, nc = r + dr, c + dc
                        
                        if (dr or dc) and 0 <= nr < n and 0 <= nc < n:
                            trees[nr][nc].append(1)

    for r in range(n):
        for c in range(n):
            land[r][c] += array[r][c]

result = sum(len(cell) for row in trees for cell in row)
print(result)