import random
def calValue(Mano):
    A1 = 0
    while True:
        Value = 0
        temp = A1
        for P, N in Mano:
            if N in "JQK":
                Value += 10
            elif N == "A":
                if temp != 0:
                    Value +=1
                    temp -= 1
                else:
                    Value += 11
                
            else:
                Value += int(N)
        if Value <= 21: 
            return Value
        A1 += 1
        if temp != 0:
            return Value
def jalar(Mano):
    A = random.choice(Baraja)
    Baraja.remove(A)
    Mano.append(A)
Baraja = []
Catalog ="A234567890JQK"
Palos ="♤♡♧♢"
for P in Palos:
    for i in Catalog:
        if i == "0":
            Baraja.append([P,"10"])
        else:
            Baraja.append([P,i])
print(calValue([["A","A"],["A","A"],["A","A"],["A","A"]]))
Mano = []
Dealer = []
for i in range(2):
    jalar(Mano)
    jalar(Dealer)
Continue = True
Player = 0
DealerValue = 0
Especial = False
if calValue(Mano) == calValue(Dealer): 
    Continue = False
    Especial = True
while Continue:
    Player = calValue(Mano)
    DealerValue = calValue(Dealer)
    if Player >= 21: break
    if DealerValue >21: break
    print("Tu mano:")
    for P, N in Mano: print(f"{P} {N}")
    print(f"Tu mano vale {Player}")
    print("Dealer:")
    for P, N in Dealer[:-1]: print(f"{P} {N}")
    print("? ?")
    print(f"Las cartas visibles del dealer valen {calValue(Dealer[:-1])}")
    while True:
        respuesta = input("(J)alar o (P)arar: ")
        if respuesta.lower() == "j":
            jalar(Mano)
            break
        elif respuesta.lower() == "p":
            Continue = False
            break
        print("Respuesta no valida")
while True:
    jalar(Dealer)
    if (17 <= calValue(Dealer)) or (calValue(Dealer)>Player):
            break

print("Tu mano:")
for P, N in Mano: print(f"{P} {N}")
print(f"Tu mano vale {Player}")
print("Dealer:")
for P, N in Dealer: print(f"{P} {N}")
print(f"Las cartas del dealer valen {calValue(Dealer)}")
if Especial:
    print("Empataron")
elif Player == 21:
    print("Tienes 21 Ganaste")
elif Player>21:
    print(f"Tienes {Player} te pasaste de 21 perdiste")
elif DealerValue == 21:
    print(f"Dealer tiene 21 perdiste")
elif DealerValue > 21:
    print(f"Dealer tiene {DealerValue} se pasa de 21 Ganaste")
elif DealerValue == Player:
    print("Empataron, se te devuelve el dinero")
elif DealerValue < Player:
    print(f"Tu({Player}) tienes mas puntos que el dealer({DealerValue}) \nGanaste")
else:
    print(f"El dealer({DealerValue}) tiene mas puntos que tu ({Player}) \nPerdiste")