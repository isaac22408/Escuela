for N in range(0,100001):
    C = 0
    for i in range(1,N//2 +1):
        if N % i == 0:
            C += i
    if C == N:
        print(N)