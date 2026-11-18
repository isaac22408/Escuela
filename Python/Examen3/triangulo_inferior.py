import numpy as np
import random 
numero = random.randint(4,12)
matrix = np.zeros((numero,numero), str)
for x in range(numero):
    for y in range(numero):
        if x>y:
            matrix[x,y] = "*"
        else:
            matrix[x,y] = "0"
file = open("triangulo_inferior.txt", "x")
texto = ""
for i in matrix:
    print(" ".join(i))
    texto = texto + " ".join(i)+"\n"
file.write(texto)