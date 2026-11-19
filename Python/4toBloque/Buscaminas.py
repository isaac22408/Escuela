import numpy as np
import random
def Initialize(dimension: int, numeroMinas :int):
    """Inicia las variantes para un juego de buscaminas
    Args:
        dimension (int): El tamaño del cuadrado del tablero de juego
        numeroMinas (int): El numero de minas en el tablero
    Returns:
        MinasMap: un arreglo 2d de bool que indica posiciones de las minas, 
        InteractionMap: arreglo 2d de int que representa las interraciones del jugador y las deribadas
        RenderMap: arreglo 2d de str que contiene lo que el jugador ve evitandolo recalcular en cada ciclo
    """
    MinasMap = np.zeros((dimension,dimension), bool)
    InteractionMap = np.zeros((dimension, dimension), int)
    RenderMap = np.zeros((dimension,dimension), str)
    Minas = []
    for _ in range(numeroMinas):
        while(True):
            aleatorio = random.randint(0,dimension**2-1)
            if aleatorio not in Minas: 
                Minas.append(aleatorio)
                break
    for i in Minas:
        MinasMap[i%dimension,i//dimension] = True
    for x in range(dimension):
        for y in range(dimension):
            RenderMap[x,y] = "*"
    return (MinasMap,InteractionMap,RenderMap)
def CambiarBandera(x,y,InteractionMap,RenderMap):
    """Coloca o quita una bandera en la posicion indicada en el Interracion map y render map indicados
    Args:
        x (int): Dimencion x de la posicion
        y (int): Dimencion y de la posicion
        InteractionMap: Array2D int que representa el estado de las casillas
        RenderMap: Array2D str que contiene como el jugador ve las casillas 
    Returns:
        Devuelve True si el cambio fue exitoso, devuelve False si la casilla estaba revelada
    """
    i = InteractionMap[x,y]
    if i == 0:
        InteractionMap[x,y] = -1
        RenderMap[x,y] = "F"
    elif i == -1:
        InteractionMap[x,y] = 0
        RenderMap[x,y] = "*"
    else:
        return False
    return True
def RevelarCasilla(x,y,InteractionMap,RenderMap,MinasMap):
    """Coloca o quita una bandera en la posicion indicada en el Interracion map y render map indicados
    Args:
        x (int): Dimencion x de la posicion
        y (int): Dimencion y de la posicion
        InteractionMap: Array2D int que representa el estado de las casillas
        RenderMap: Array2D str que contiene como el jugador ve las casillas 
        MinasMap: Array2D bool que contiene las ubicaciones de las minas
    Returns:
        Devuelve 0 si no habia mina, devuelve 1 si habia mina, Devuelve -1 si la casilla tenia bandera o ya estaba revelada
    """
    #Todo
    TargetStatus = InteractionMap[x,y]
    if(TargetStatus != 0):
        return -1
    elif(MinasMap[x,y]==True):
        RenderMap[x,y]="M"
        return 1
    else:
        alrededor = ContarMinasAlrededor(x,y,MinasMap)
        InteractionMap[x,y]=1
        if alrededor==0:
            RenderMap[x,y]=" "
            Direcciones = [(1,1),(1,0),(1,-1),(0,1),(0,-1),(-1,1),(-1,0),(-1,-1)]
            for direccion in Direcciones:
                tempx = x-direccion[0]
                tempy = y-direccion[1]
                if ((len(MinasMap)-1)<tempx)or (tempx<0)or((len(MinasMap)-1)<tempy)or(tempy<0):
                    continue
                RevelarCasilla(tempx,tempy,InteractionMap,RenderMap,MinasMap)
        else:
            RenderMap[x,y]=str(alrededor) 
        return 0

def ContarMinasAlrededor(x,y, MinasMap):
    """Cuenta cuantas minas hay alrededor de la casilla indicada sin considerarse a si misma
    Args:
        x (int): Dimencion x de la posicion
        y (int): Dimencion y de la posicion
        MinasMap: Array2D bool que contiene las ubicaciones de las minas
    Returns:
        int: cantidad de minas alrededor de la casilla
    """
    Direcciones = [(1,1),(1,0),(1,-1),(0,1),(0,-1),(-1,1),(-1,0),(-1,-1)]
    count = 0
    for direccion in Direcciones:
        tempx = x-direccion[0]
        tempy = y-direccion[1]
        if ((len(MinasMap)-1)<tempx)or (tempx<0)or((len(MinasMap)-1)<tempy)or(tempy<0):
            continue
        if MinasMap[tempx,tempy]:
            count+=1
    return count
def DibujarMapa(RenderMap):
    """Dibuja el mapa utilizando "X" como cordenada horizontal y "Y" como cordenada vertical
    Args:
        RenderMap: Array2D str que contiene como el jugador ve las casillas """
    #Todo
if __name__ == "__main__":
    dimension = 5
    minas = 3
    mapaMinas, MapaInteracciones, MapaRenderizado = Initialize(dimension,minas)
    print(RevelarCasilla(0,0,MapaInteracciones,MapaRenderizado,mapaMinas))
    print(mapaMinas)
    print(MapaRenderizado)
