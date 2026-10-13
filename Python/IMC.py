nombre = input("Nombre >")
if not nombre:
    raise SystemExit("No puede ser vacio")
edad = int(input("Edad > "))
if (18 > edad) | (edad > 60):
    raise SystemExit("Fuera de rango(Esperado 18 a 60)")
peso = float(input("Peso > "))
if (30 > peso) | (peso > 200):
    raise SystemExit("Visita tu medico (rango esperado 30 a 200)")
estatura = float(input("Altura (En Metros)> "))
if (1.5 > estatura) | (estatura > 2.3):
    raise SystemExit("Unidad equivocada o tus medidas se salen de rango(1.5 a 2.3")
indice = peso / estatura ** 2
print(indice)
if indice < 18:
    print(f"{nombre} pesas poco")
elif indice < 25: 
    print(f"{nombre} estas en tu peso ideal")
else:
    print(f"{nombre} pesas mucho")