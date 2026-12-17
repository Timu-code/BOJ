n = int(input())
total = 0

for _ in range(n):
    time, d = input().split()
    h, m = map(int, time.split(':'))
    start = h * 60 + m

    for t in range(start, start + int(d)):
        if 420 <= t % 1440 < 1140:
            total += 10
        else:
            total += 5

print(total)