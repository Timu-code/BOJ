for _ in range(int(input())):
    s = input()
    n = int(len(s) ** 0.5)

    for i in range(n - 1, -1, -1):
        print(s[i::n], end='')
    print()