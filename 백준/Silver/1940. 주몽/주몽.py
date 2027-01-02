import sys

input = sys.stdin.readline

n = int(input())
m = int(input())
aray = list(map(int, input().split()))
aray.sort()

left = 0
right = n - 1
count = 0

while left < right:
    total = aray[left] + aray[right]

    if total == m:
        count += 1
        left += 1
        right -= 1
        
    elif total < m:
        left += 1
        
    else:
        right -= 1

print(count)