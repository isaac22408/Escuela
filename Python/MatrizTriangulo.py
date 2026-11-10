import numpy as np
n=7
##################################################################
#############################LLENO NORMAL#########################
##################################################################
matriz = np.full((n, n*2), " ", dtype=str)

for fila in range(n):
    for columna in range(n*2):
        if (n-fila-1<columna) and (n+fila+1>columna):
            matriz[fila, columna] = "*"

for fila in matriz:
    print("".join(fila))
print()
##################################################################
#############################VACIO NORMAL#########################
##################################################################
matriz = np.full((n, n*2), " ", dtype=str)

for fila in range(n-1):
    for columna in range(n*2):
        if (n-fila==columna) or (n+fila==columna):
            matriz[fila, columna] = "*"
for columna in range(1,n*2):
    matriz[-1,columna]= "*"
for fila in matriz:
  print("".join(fila))
##################################################################
#############################LLENO ALREVEZ########################
##################################################################
matriz = np.full((n, n*2), " ", dtype=str)

print()
for fila in range(n):
    for columna in range(n*2):
        if (n-fila-1<columna) and (n+fila+1>columna):
            matriz[-1-fila, columna] = "*"

for fila in matriz:
    print("".join(fila))
print()
##################################################################
#############################VACIO ALREVEZ########################
##################################################################
matriz = np.full((n, n*2), " ", dtype=str)

for fila in range(n-1):
    for columna in range(n*2):
        if (n-fila==columna) or (n+fila==columna):
            matriz[-1-fila, columna] = "*"
for columna in range(1,n*2):
    matriz[0,columna]= "*"
for fila in matriz:
  print("".join(fila))

print()

##################################################################
#############################RELOG ARENA LLENO####################
##################################################################
matriz = np.full((n*2, n*2), " ", dtype=str)

print()
for fila in range(n):
    for columna in range(n*2):
        if (n-fila-1<columna) and (n+fila+1>columna):
            matriz[-1-n-fila, columna] = "*"
for fila in range(n):
    for columna in range(n*2):
        if (n-fila-1<columna) and (n+fila+1>columna):
            matriz[n-1+fila, columna] = "*"
for fila in matriz:
  print("".join(fila))

matriz = np.full((n*2-1, n*2), " ", dtype=str)

print()
##################################################################
#############################ROMBO LLENO##########################
##################################################################
for fila in range(n):
    for columna in range(n*2):
        if (n-fila-1<columna) and (n+fila+1>columna):
            matriz[fila, columna] = "*"
for fila in range(n):
    for columna in range(n*2):
        if (n-fila-1<columna) and (n+fila+1>columna):
            matriz[-1-fila, columna] = "*"
for fila in matriz:
  print("".join(fila))
print()
##################################################################
############################RELOG ARENA VACIO#####################
##################################################################
matriz = np.full((n*2-1, n*2), " ", dtype=str)

for fila in range(n-1):
    for columna in range(n*2):
        if (n-fila==columna) or (n+fila==columna):
            matriz[-n-fila, columna] = "*"
for fila in range(n-1):
    for columna in range(n*2):
        if (n-fila==columna) or (n+fila==columna):
            matriz[n-1+fila, columna] = "*"
for columna in range(1,n*2):
    matriz[-1,columna]= "*"
    matriz[0,columna]= "*"

for fila in matriz:
  print("".join(fila))
##################################################################
#############################CASA#################################
##################################################################
matriz = np.full((29, 30), " ", dtype=str)
#techo
n=15
for fila in range(n-1):
    for columna in range(n*2):
        if (n-fila==columna) or (n+fila==columna):
            matriz[fila, columna] = "*"
for columna in range(1,n*2):
    matriz[n-1,columna]= "*"
#pared
n=25
for fila in range(14):
    for columna in range(n):
        if columna == 0 or columna == n-1:
            matriz[14+fila, 3+columna] = "*"
#piso
for columna in range(30):
    matriz[-1,columna]= "*"
#ventana
for fila in range(7):
    for columna in range(7):
        if fila == 0 or fila == 3 or fila == 6 or columna == 0 or columna == 3 or columna == 6:
            matriz[18+fila, 5+columna] = "*"
            matriz[18+fila, 19+columna] = "*"

#puerta
for fila in range(7):
    for columna in range(5):
        if fila == 0 or columna == 0 or columna == 4:
            matriz[21+fila, 13+columna] = "*"



for fila in matriz:
  print("  ".join(fila))
