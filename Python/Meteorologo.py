import os, numpy, matplotlib.pyplot as plt
def cargar_datos(path:str):
    if(not os.path.exists(path)):
        return None
    text = open(path).read()
    EntradaCrudo = text.split("\n", -1)
    if(not EntradaCrudo ):
        return False
    dias = numpy.arange(50,dtype=numpy.uint8)
    temperaturas = numpy.arange(50,dtype=numpy.float32)
    radiaciones = numpy.arange(50,dtype=numpy.float32)
    for i in range(len(EntradaCrudo)):
        ls = str(EntradaCrudo[i]).split(",")
        if(len(ls)!=3):
            return None
        dias[i]=numpy.uint8(ls[0])
        temperaturas[i]=numpy.float32(ls[1])
        radiaciones[i]=numpy.float32(ls[2])
    return [dias,temperaturas,radiaciones]
def analizar_clima(temperaturas: numpy.Array2D[numpy.float32],radiaciones: numpy.Array2D[numpy.float32]):
    print(sum(temperaturas)/len(temperaturas))
    print(max(temperaturas))
    print(sum(radiaciones)/len(radiaciones))
    print(numpy.where(max(temperaturas)== temperaturas)[0][0])
def graficar_clima(dias: numpy.Array2D[numpy.uint8],temperaturas: numpy.Array2D[numpy.float32],radiaciones: numpy.Array2D[numpy.float32]):
    fig, ax = plt.subplots(2,1)
    ax[0].plot(numpy.asarray(dias),numpy.asarray(temperaturas),"o",color="red")
    ax[0].grid(True)
    ax[0].set_ylabel("°C")
    ax[0].set_title("Registro Semanal de temperatura")
    ax[1].bar(numpy.asarray(dias),numpy.asarray(radiaciones))
    ax[1].set_xlabel("Dia")
    ax[1].set_ylabel("W/m²")
    ax[1].set_title("Radiacion Solar")
    ax[1].grid(True)
    plt.show()
Datos = cargar_datos("climaHermosillo.txt")
print(analizar_clima(Datos[1],Datos[2]))
graficar_clima(Datos[0],Datos[1],Datos[2])