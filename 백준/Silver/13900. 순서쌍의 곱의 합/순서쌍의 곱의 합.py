import sys

input = sys.stdin.readline

n = int(input())
array = list(map(int, input().split()))
 
print((sum(array) * sum(array) - sum(x * x for x in array)) // 2)