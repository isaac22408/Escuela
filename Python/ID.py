import time
n1 = input ("Primer nombre")
if(not n1):
    raise SystemExit("No puede quedar vacio")
n2 = input("Segundo nombre (Puede quedar vacio)>")
a1 = input("Primer apellido >")
if(not a1):
    raise SystemExit("No puede quedar vacio")
a2 = input ("Segundo apellido (Puede quedar vacio >") or "X"
print((a1[0:2]+a2[0]+n1[0]).upper())
