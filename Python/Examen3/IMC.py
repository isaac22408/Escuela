import numpy as np
def cargar_datos_csv(nombre_archivo: str) -> tuple[list[str], np.ndarray]:
    """Lee el archivo CSV de precipitacion y separa fechas y precipitaciones.

    Args:
        nombre_archivo (str): Ruta del archivo CSV de entrada.

    Returns:
        tuple: Una tupla (nombres, pesos, alturas) donde 'nombres' es una lista
            de cadenas, 'pesos' es un arreglo 1D de NumPy (int) y 'alturas' es un arreglo 1D de NumPy (float).
    """
    nombres = []
    pesos = []
    alturas = []
    try:
        with open(nombre_archivo, "r", encoding="utf-8") as archivo:
            encabezado = next(archivo, None)  # Omitir la primera línea
            for linea in archivo:
                linea = linea.strip()
                if linea:
                    partes = linea.split(",")
                    nombres.append(partes[0])
                    pesos.append(int(partes[1]))
                    alturas.append(float(partes[2]))

    except FileNotFoundError:
        print(f"Error: No se encontró el archivo '{nombre_archivo}'.")
        return [], np.array([]), np.array([])
    
    return fechas, np.array(pesos), np.array(alturas)
if __name__ == "__main__":
    nombres, pesos, alturas = cargar_datos_csv("datos_entrada_imc.csv")
    IMCs = []
    Clasificacion = []
    for peso, altura in (pesos, alturas):
        IMC = peso/(altura**2)
        IMCs.append(IMC)
        if IMC < 17:
            Clasificacion.append("Bajo peso extremo")
        elif IMC < 18.5:
            Clasificacion.append("Bajo peso")
        elif IMC < 25:
            Clasificacion.append("Normal")
        elif IMC < 30:
            Clasificacion.append("Sobrepeso")
        elif IMC < 35:
            Clasificacion.append("Obesidad grado I")
        elif IMC < 40:
            Clasificacion.append("Obesidad grado II")
        else:
            Clasificacion.append("Obesidad grado III")
    print("Clasificacion de personaje:")
    for i in range(nombres):
        print(f"Fecha: {nombres[i]} | Precio de apertura: ${apertura[dia]:10,.2f} | Precio de cierre: ${cierre[dia]:10,.2f} | Variación porcentual: {variacion[dia]:10,.2f}%") 
