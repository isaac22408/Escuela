numero =str(int( input("Numero >")))
numero = numero.rjust(4,"0")
print(f"Son {numero[:-3]} millares\nSon {numero[-3]} centenas\nSon {numero[-2]} decenas\nSon {numero[-1]} unidades")
