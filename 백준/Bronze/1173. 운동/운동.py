N, m, M, T, R = map(int, input().split())

if m + T > M:
    print(-1)
    
else:
    current, done, time = m, 0, 0
    
    while done < N:
        if current + T <= M:
            current += T
            done += 1
            
        else:
            current = max(m, current - R)
            
        time += 1
        
    print(time)