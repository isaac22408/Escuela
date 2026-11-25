from random import choice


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
    A = choice(Baraja)
    Baraja.remove(A)
    Mano.append(A)
#############################################################################################################################
################################################ FIN DE LAS DEFINICIONES ####################################################
#############################################################################################################################
platano= 1000
Catalog ="A234567890JQK"
Palos ="♤♡♧♢"
print(f"Tienes {platano}.")
while True:
    bet = input("Cuanto quieres apostar?")
    if not bet.isnumeric():
        print("Tiene que ser un numero")
        continue
    bet = int(bet)
    if bet > platano:
        print("No puedes apostar dinero que no tienes")
        continue
    if bet <= 0:
        print("APUESTA COBARDE!")
        continue
    break
Jugando = True
while Jugando:
    Baraja = []
    for P in Palos:
        for i in Catalog:
            if i == "0":
                Baraja.append([P,"10"])
            else:
                Baraja.append([P,i])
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
        platano-=int(bet)
        print(f"Tienes {Player} te pasaste de 21 perdiste")
    elif DealerValue == 21:
        platano-=int(bet)
        print("Dealer tiene 21 perdiste")
    elif DealerValue > 21:
        print(f"Dealer tiene {DealerValue} se pasa de 21 Ganaste")
        platano+=int(bet)
    elif DealerValue == Player:
        print("Empataron, se te devuelve el dinero")
    elif DealerValue < Player:
        print(f"Tu({Player}) tienes mas puntos que el dealer({DealerValue}) \nGanaste")
        platano+=int(bet)
    else:
        print(f"El dealer({DealerValue}) tiene mas puntos que tu ({Player}) \nPerdiste")
        platano-=int(bet)
    print(f"Tienes {platano}.")
    while platano>0:
        bet = input("Cuanto quieres apostar(\"S\" para terminar)?")
        if bet.upper() == "S":
            print(f"Sales caminando rapido para no ser tentado de apostar tus {platano}")
            Jugando = False
            break
        if not bet.isnumeric():
            print("Tiene que ser un numero")
            continue
        bet = int(bet)
        if bet > platano:
            print("No puedes apostar dinero que no tienes")
            continue
        if bet <= 0:
            print("APUESTA COBARDE!")
            continue
        break
    if platano<=0:
        print("BANCAROTA\nTe hecharon del casino...")
        break
