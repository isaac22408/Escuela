import random
rmin = 1
rmax = 100
Guess = 0
Secreto = random.randint(rmin, rmax)
intentos = 0
TryCap = 5
print(Secreto)
while (Secreto != Guess)&(TryCap>intentos):
    Guess = int(input(f"Adivina[{rmin}, {rmax}]> "))
    if Guess < Secreto:
        print("Muy bajo")
        rmin = Guess+1
    if Guess > Secreto:
         print("Muy alto")
         rmax = Guess -1
    intentos+=1
if(Secreto==Guess):
   print(f"Correcto el numero era {Secreto}\nLo intententaste un total de {intentos}")
else :
    print("Te quedaste sin intentos, el numero era "+str(Secreto))