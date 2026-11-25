import tkinter
from tkinter import messagebox
import numpy as np
import random

__JuegoTerminado__ = False
Direcciones = [(1,1),(1,0),(1,-1),(0,1),(0,-1),(-1,1),(-1,0),(-1,-1)]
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
    if not (1 <= numeroMinas < dimension**2):
        raise ValueError("Cantidad de minas invalida")
    MinasMap = np.zeros((dimension,dimension), bool)
    InteractionMap = np.zeros((dimension, dimension), int)
    RenderMap = np.full((dimension,dimension),"*", str)
    Minas = random.sample(range(dimension**2), numeroMinas)

    for i in Minas:
        MinasMap[i%dimension,i//dimension] = True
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
<<<<<<< HEAD
=======
    #Todo
>>>>>>> 39655d47f27f4e1669f9382d4ff4e2e9c48f541e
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
    count = 0
    for direccion in Direcciones:
        tempx = x-direccion[0]
        tempy = y-direccion[1]
        if ((len(MinasMap)-1)<tempx)or (tempx<0)or((len(MinasMap)-1)<tempy)or(tempy<0):
            continue
        if MinasMap[tempx,tempy]:
            count+=1
    return count
def UpdateTk(Botones,RenderMap):
<<<<<<< HEAD
    """Actualiza el texto de los botones para reflejar el estado actual
    Args:
        RenderMap: Array2D str que contiene como el jugador ve las casillas 
        Botones: Lista de botones de TK
    """
=======
>>>>>>> 39655d47f27f4e1669f9382d4ff4e2e9c48f541e
    for x in range(len(RenderMap)):
        for y in range(len(RenderMap)):
            Botones[x,y].config(text=RenderMap[x,y])
    return
def ComprobarVictoria(InteractionMap, MinasMap):
<<<<<<< HEAD
    """Comprueba si se ha ganado la partida
    Args:
        InteractionMap: Array2D int que representa el estado de las casillas
        MinasMap: Array2D bool que contiene las ubicaciones de las minas
    Returns:
        Bool
    """
=======
>>>>>>> 39655d47f27f4e1669f9382d4ff4e2e9c48f541e
    return np.all(InteractionMap[~MinasMap] == 1)
def ClickIzquierdo(x,y,InteractionMap,RenderMap,MinasMap,Botones):
    """Wrapper para la funcion revelar casilla en TK
    Args:
        x (int): Dimencion x de la posicion
        y (int): Dimencion y de la posicion
        InteractionMap: Array2D int que representa el estado de las casillas
        RenderMap: Array2D str que contiene como el jugador ve las casillas 
        MinasMap: Array2D bool que contiene las ubicaciones de las minas
        Botones: Lista de botones de TK"""
    global __JuegoTerminado__
    if __JuegoTerminado__:
        return
    T = RevelarCasilla(x,y,InteractionMap,RenderMap,MinasMap)
    UpdateTk(Botones,RenderMap)
    if T == 1:
        RenderMap[MinasMap] = "M"
        UpdateTk(Botones,RenderMap)
        _ = messagebox.showinfo("Buscaminas", "¡Perdiste!")
        __JuegoTerminado__ = True
    elif ComprobarVictoria(InteractionMap, MinasMap):
        _ = messagebox.showinfo("Buscaminas", "¡Ganaste!")
        __JuegoTerminado__ = True
def ClickDerecho(x,y,InteractionMap,RenderMap,Botones):
    """Wrapper para la funcion revelar casilla en TK
        Args:
            x (int): Dimencion x de la posicion
            y (int): Dimencion y de la posicion
            InteractionMap: Array2D int que representa el estado de las casillas
            RenderMap: Array2D str que contiene como el jugador ve las casillas 
            MinasMap: Array2D bool que contiene las ubicaciones de las minas
            Botones: Lista de botones de TK"""
    global __JuegoTerminado__
    if __JuegoTerminado__:
        return
    _ = CambiarBandera(x,y,InteractionMap,RenderMap)
    UpdateTk(Botones,RenderMap)
<<<<<<< HEAD
def Restart(RenderMap,MinasMap,InteractionMap):
    """Restaura el juego a su estado original y genera nuevas ubicaciones de minas
    Args:
        InteractionMap: Array2D int que representa el estado de las casillas
        RenderMap: Array2D str que contiene como el jugador ve las casillas 
        MinasMap: Array2D bool que contiene las ubicaciones de las minas"""
    InteractionMap.fill(0)
    RenderMap.fill("*")
    numeroMinas = 0
    for i in MinasMap:
        for o in i:
            if o:
                numeroMinas+=1
    MinasMap.fill(False)
    Minas = random.sample(range(dimension**2), numeroMinas)

    for i in Minas:
        MinasMap[i%dimension,i//dimension] = True
    global __JuegoTerminado__
    __JuegoTerminado__ = False
def RestartTK(RenderMap,MinasMap,InteractionMap,Botones):
    """Wrapper de la funcion Restart junto a UpdateTK para uso en TK
    Args:
        InteractionMap: Array2D int que representa el estado de las casillas
        RenderMap: Array2D str que contiene como el jugador ve las casillas 
        MinasMap: Array2D bool que contiene las ubicaciones de las minas
        Botones: Lista de botones de TK"""
    Restart(RenderMap,MinasMap,InteractionMap)
    UpdateTk(Botones,RenderMap)
=======
    
>>>>>>> 39655d47f27f4e1669f9382d4ff4e2e9c48f541e
def InizializeTK(RenderMap,MinasMap,InteractionMap, NombreDeVentana:str="Buscaminas"):
    """Inicia la ventana de TKinter basado en las propiedades de RenderMap poniendo de forma inicial el contenido del mismo 
    Args:
            InteractionMap: Array2D int que representa el estado de las casillas
            RenderMap: Array2D str que contiene como el jugador ve las casillas 
            MinasMap: Array2D bool que contiene las ubicaciones de las minas
            NombreDeVentana (str): Nombre de la ventana de TKinter(Por defecto es "Buscaminas")
    Returns:
            TKRoot
    """
    Tamaño = len(RenderMap)
    root = tkinter.Tk()
    root.title(NombreDeVentana)
    Main = tkinter.Frame(root,padx=10,pady=10)
    Main.grid()
    tkinter.Label(Main,text=NombreDeVentana).grid(row=0,column=0)
    GameZone = tkinter.Frame(Main)
    Botones = np.zeros((Tamaño,Tamaño), object)
    GameZone.grid(column=0,row=1,sticky=(tkinter.W,tkinter.E,tkinter.S), padx=10,pady=10)
    for y in range(Tamaño):
        for x in range(Tamaño):
            boton = tkinter.Button(GameZone,text=RenderMap[x,y],width=2,height=2,command=lambda cx=x, cy=y: ClickIzquierdo(cx,cy,InteractionMap,RenderMap,MinasMap, Botones))
            boton.bind("<Button-3>",lambda event, cx=x,cy=y:ClickDerecho(cx,cy,InteractionMap,RenderMap,Botones))
            boton.grid(row=y,column=x)
            Botones[x,y] = boton
    tkinter.Button(Main,text="Restart",pady=5,command=lambda :RestartTK(RenderMap,MinasMap,InteractionMap,Botones)).grid(column=0,row=2)
    return root
if __name__ == "__main__":
    dimension = 10
    minas = 8
    mapaMinas, MapaInteracciones, MapaRenderizado = Initialize(dimension,minas)
    TKRoot = InizializeTK(MapaRenderizado,mapaMinas,MapaInteracciones)

    TKRoot.mainloop()