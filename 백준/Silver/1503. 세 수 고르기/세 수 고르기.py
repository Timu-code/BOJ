import sys

input = sys.stdin.readline

n, m = map(int, input().split())
s = set(map(int, input().split())) if m else set()

array = [i for i in range(1, 1002) if i not in s]
result = 10**9

for i in range(len(array)):
    x = array[i]
    
    for j in range(i, len(array)):
        y = array[j]
        
        for k in range(j, len(array)):
            p = x * y * array[k]
            result = min(result, abs(n - p))
            
            if p >= n:
                break
            
        if x * y * y >= n:
            break

print(result)