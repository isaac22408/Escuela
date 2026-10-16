
mov = int(input("Numero de movimiento > "))
frase = input("Frase(Solo se cifraran los caracteres alfabeticos) > ")
alfabeto="ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz"
out = ""
for i in frase:
    if i in alfabeto:
        out += alfabeto[(alfabeto.index(i)+ mov)%len(alfabeto)]
    else:
        out += i
print(out)

def cifrar(frase, mov):
    alfabeto="ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz"
    out = ""
    for i in frase:
        if i in alfabeto:
            out += alfabeto[(alfabeto.index(i)+ mov)%len(alfabeto)]
        else:
            out += i
    return out
def descifrar(frase,mov):
    return cifrar(frase,- int(mov))

print(descifrar(cifrar(frase,mov),mov ))