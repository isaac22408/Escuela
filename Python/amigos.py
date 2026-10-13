Lista = []
Limit = 1000
for N in range(0,Limit+1):
    C = 0
    for i in range(1,N//2 +1):
        if N % i == 0:
            C += i
    Lista.append(C)
for N in range(0,Limit):
    if Lista[N]<Limit+1  and N != Lista[N] and N == Lista[Lista[N]]:
        print(f"{N} es amigo de {Lista[N]}")
        Lista[Lista[N]]=0
