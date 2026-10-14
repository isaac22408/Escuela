def max_de_tres(a,b,c):
    if a>b:
        if a>c:
            return a
        else:
            return c
    else:
        if b>c:
            return b
        else:
            return c
a = int(input("A= "))
b = int(input("B= "))
c = int(input("C= "))
print(max_de_tres(a,b,c))