n = int(input())
cards = list(map(int, input().split()))

score = 0
prev = 0

for x in cards:
    if x != prev + 1:
        score += x
    prev = x

print(score)