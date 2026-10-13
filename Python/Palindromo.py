Usuario = input("Incertar frase >")
Sin = Usuario.replace(" ","")
Reverse = ""
for C in Sin:
    Reverse = C + Reverse
if Sin == Reverse:
    print("Son palindromos")
else:
    print("No es un palindromo")