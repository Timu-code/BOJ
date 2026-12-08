import sys

input = sys.stdin.readline

n = int(input())
c = list(map(int, input().split()))
result = sum(c)

if result == 0:
    print(n // 2)
    
else:
    for i in range(n):
        if c[i] > 0:
            break
        
    c = c[i:] + c[:i]

    length = 0
    for x in c:
        if x > 0:
            result += (length + 1) // 2
            length = 0
            
        else:
            length += 1
            
    result += (length + 1) // 2

    print(result)