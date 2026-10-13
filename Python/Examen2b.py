#Jorge Isaac Avila Manzanares
print("Este programa dibuja un rombo vacio de altuna N2+1 segun la altura indicada por el usuario y caracter indicado por el usuario")
A = int(input("Altura del rombo(Debe ser un numero natural) >"))
if A<1:
    raise SystemExit("La altura debe ser al menos de 1")
C = input("Caracter a utilizar(Solo puede ser un caracter de largo)")
F = " "
if len(C) != 1:
    raise SystemExit("Solo puede ser un caracter")
if C == " ":
    F = "M"
for i in range(1, A+1):
    print((F*(A-i+1))+(C+(F*(i*2-1))[1:])[:-1]+C)
if True:
    i = A+1
    print((F*(A-i))+(C+(F*(i*2-1))[1:])[:-1]+C)
for i in range(A,0, -1):
    print((F*(A-i+1))+(C+(F*(i*2-1))[1:])[:-1]+C)