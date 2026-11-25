import math, time
def es_perfecto(N):
    C = 0
    for i in range(1,N//2+1):
        if N % i == 0:
            C += i
    if C == N:
        return True
    else:
        return False


def es_primo(n):
    for i in range(2, math.floor(math.sqrt(n)+1)):
        if n%i==0:
            return False
    return True

def ComprobarContraseña(C):
    upper = False 
    lower = False
    numeric = False 
    especial = False
    if len(C)<10:
        return False
    for l in str(C):
        if l.isupper():
            upper= True
        if l.islower():
            lower = True 
        if l.isnumeric():
            numeric = True 
        if l in "!@#$%&*":
            especial = True
    if not (upper and lower and numeric and especial):
        return False
    else:
        return True