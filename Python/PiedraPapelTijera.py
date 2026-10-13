import random
A= ["piedra", "papel", "tijeras"] 
print("1) Piedras \n 2) Papel \n 3) Tijeras")
U = int(input("Elige uno >"))
if (1>U)|(U>3):
    raise SystemExit("Fuera de rango")
M = random.randint(1,3)
print(f"Maquina eliguio {A[M-1]}")
if M==U:
    print("Empate")
elif(U-M==1 )| (U-M==-2):
    print(f"{A[U-1]} le gana a {A[M-1]} \nUsuario gana")
else:
    print("{A[M-1]} le gana a {A[U-1]} \nMaquina gana")