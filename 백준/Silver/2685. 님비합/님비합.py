import sys

input = sys.stdin.readline

for _ in range(int(input())):
    b, x, y = map(int, input().split())
    result = 0
    place = 1

    while x > 0 or y > 0:
        digit = (x % b + y % b) % b
        result += digit * place
        x //= b
        y //= b
        place *= b

    print(result)