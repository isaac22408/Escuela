N = abs(int(input("Numero > ")))
Primo = True 
for i in range(2, N):
    if N % i == 0:
        Primo = False
        print(i)
        break
if Primo:
    print(f"{N} es primo")
else:
    print(f"{N} no es primo")