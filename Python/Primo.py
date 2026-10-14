import math
def es_primo(n):
    for i in range(2, math.floor(math.sqrt(n)+1)):
        if n%i==0:
            return False
    return True
n = int(input("n= "))
ind = es_primo(n)
if ind:
    print("Es primo")
else:
    print("No es primo")
