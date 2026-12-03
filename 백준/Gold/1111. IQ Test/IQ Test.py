import sys

input = sys.stdin.readline

n = int(input())
array = list(map(int, input().split()))

if n == 1:
    print('A')
    
elif n == 2:
    if array[0] == array[1]:
        print(array[0])
    else:
        print('A')
        
else:
    if array[0] == array[1]:
        a = 1
        b = 0
        
    elif (array[2] - array[1]) % (array[1] - array[0]) != 0:
        print('B')
        exit()
        
    else:
        a = (array[2] - array[1]) // (array[1] - array[0])
        b = array[1] - array[0] * a

    for i in range(n - 1):
        if array[i] * a + b != array[i + 1]:
            print('B')
            break
    else:
        print(array[-1] * a + b)