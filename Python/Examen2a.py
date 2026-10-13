#Jorge Isaac Avila Manzanares
print("Este programa te pide una contraseña y te dice si es segura o no segun las condiciones definidas en el.")
C = input("Añadir contraseña. \nDebe contener al menos 10 caracteres \nAl menos un caracter especial entre !@#$%&*\nAl menos una mayuscula\nAl menos una minuscula\nAl menos un numero > ")
longitud = False 
upper = False 
lower = False
numeric = False 
especial = False
if len(C)>=10:
    longitud= True 
for l in str(C):
    if l.isupper():
        upper= True
for l in C:
    if l.islower():
        lower = True 
for l in C:
    if l.isnumeric():
        numeric = True 
for l in C:
    if l in "!@#$%&*":
        especial = True
if not longitud:
    print("Contraseña muy corta")
elif not upper:
    print("Sin mayusculas")
elif not lower:
    print("No minusculas")
elif not numeric:
    print("Sin numeros")
elif not especial:
    print("Sin caracteres especiales")
else:
    print("Contraseña segura")
