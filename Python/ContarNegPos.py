negativo = 0
positivo = 0 
for i in range(0,10):
    if(int(input("Insertar numero > "))<0):
        negativo += 1
    else :
        positivo+= 1
print("Son "+str(positivo)+" positivos o cero ")
print("Y son "+str(negativo)+" negativos")
    