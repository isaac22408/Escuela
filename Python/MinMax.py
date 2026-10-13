maximo = None
minimo = None
for i in range(1,11):
    temp = float(input(f"Insertar numero #{i} > "))
    if maximo == None:
        maximo = temp
        minimo = temp
    elif maximo<temp:
        maximo = temp
    elif minimo> temp:
        minimo = temp
print(f"El numero mas alto fue {maximo}\nEl mas bajo fue {minimo}")