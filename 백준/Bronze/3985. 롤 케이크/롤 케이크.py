l = int(input())
n = int(input())

cake = [0] * (l + 1)

expect_max = 0
expect_num = 1
real_max = 0
real_num = 1

for i in range(1, n + 1):
    p, k = map(int, input().split())

    if k - p + 1 > expect_max:
        expect_max = k - p + 1
        expect_num = i

    count = 0
    for j in range(p, k + 1):
        if cake[j] == 0:
            cake[j] = i
            count += 1

    if count > real_max:
        real_max = count
        real_num = i

print(expect_num)
print(real_num)