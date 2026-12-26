while True:
    a, d, v = map(int, input().split())

    if a == 0 and d == 0 and v == 0:
        break

    if (v - a) % d == 0 and (v - a) // d >= 0:
        print((v - a) // d + 1)
    else:
        print('X')