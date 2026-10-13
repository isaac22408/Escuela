Año= input("Año [1900, 2026]>")
if(Año<1900 )|( Año>2026):
    raise SystemExit("Fuera de rango")
Mes = input("Mes [1,12]>")
if(Mes<1)|(Mes>12):
    raise SystemExit("Fuera de rango")
if Mes = 2:
    Limite = 29 if Año %4==0 & Año % 100 != 0 or Año % 400 == 0 else 28
elif Mes in [4,6,9,11]:
    Limite = 30
else:
    Limite = 31
print(str(Año)[2:]+str(Mes