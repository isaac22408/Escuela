Meses = [None, "Enero","Febrero","Marzo","Abril","Mayo","Junio","Julio","Agosto","Septiembre","Octubre","Noviembre","Diciembre"]
Semana = ["Domingo","Lunes","Martes","Miercoles","Jueves","Viernes","Sabado"]
def maxDias(Año, Mes):
    if Mes == 2:
        return  29 if (Año %4==0 and  Año % 100 != 0 or Año % 400 == 0)else 28
    elif Mes in [4,6,9,11]:
        return  30
    else:
        return 31
def diaSemana(Año,Mes, Dia):
    a = (14-Mes)//12
    b= Año - a
    c = Mes + 12*a - 2
    return (Dia + b + b // 4 - b // 100 + b // 400 + (31*c) // 12)%7
while True:
    Año = int(input("Año = "))
    Mes = int(input("Mes[1,12] = "))
    if 1>Mes or Mes > 12:
        print("Fuera de rango")
        continue 
    Dia = int(input(f"Dia[1,{maxDias(Año,Mes)}] = "))
    if (1>Dia) or (Dia > maxDias(Año,Mes)):
        print("Fuera de rango")
        continue 
    print(f"{Semana[diaSemana(Año,Mes,Dia)]} {Dia} {Meses[Mes]} de {Año}")
    break 
