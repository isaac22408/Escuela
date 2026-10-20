C=[]
N=[]
for i in range(10):
    Nombre = input("Nombre del estudiante")
    Calificacion = (int(input(f"Calificacion de estudiante {Nombre}> ")))
    C.append(Calificacion)
    N.append(Nombre)
promedio = sum(C)//len(C)
encima= []
bajo = []
print(promedio)
for i in range(len(C)):
    if C[i] > promedio:
        print(f"{N[i]} es mayor que el promedio")
        encima.append([N[i],C[i]])
    else:
        print(f"{N[i]} es menor o igual al promedio")
        bajo.append([N[i],C[i]])