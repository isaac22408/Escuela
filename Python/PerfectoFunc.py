import math, time
def es_perfecto(N):
    C = 0
    for i in range(1,int(math.sqrt(N)) +1):
        if N % i == 0:
            C += i
    if C == N:
        return True
    else:
        return False
for N in range(2,10001):
    if es_perfecto(N):
        print(N)
    