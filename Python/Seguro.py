C = input("Añadir contraseña. \nDebe contener al menos 10 caracteres \nAl menos un caracter especial entre !@#$%&*\nAl menos una mayuscula\nAl menos una minuscula\nAl menos un numero > ")
def ComprobarContraseña(C):
    upper = False 
    lower = False
    numeric = False 
    especial = False
    if len(C)<10:
        return False
    for l in str(C):
        if l.isupper():
            upper= True
        if l.islower():
            lower = True 
        if l.isnumeric():
            numeric = True 
        if l in "!@#$%&*":
            especial = True
    if not (upper and lower and numeric and especial):
        return False
    else:
        return True
if ComprobarContraseña(C):
    print(f"{C} es segura")
else:
    print(f"{C} no es segura")
    
