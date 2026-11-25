import matplotlib.pyplot as plt
import numpy as np
from datetime import date, timedelta
import matplotlib.dates as mdates
from dateutil.relativedelta import relativedelta
def cargar_datos_csv(nombre_archivo: str) -> tuple[list[str], np.ndarray]:
    """Lee el archivo CSV de precipitacion y separa fechas y precipitaciones.

    Args:
        nombre_archivo (str): Ruta del archivo CSV de entrada.

    Returns:
        tuple: Una tupla (fechas, precipitacion) donde 'fechas' es una lista
            de cadenas y 'precipitaciones' es un arreglo 1D de NumPy (float).
    """
    fechas = []
    precipitaciones = []
    try:
        with open(nombre_archivo, "r", encoding="utf-8") as archivo:
            encabezado = next(archivo, None)  # Omitir la primera línea
            for linea in archivo:
                linea = linea.strip()
                if linea:
                    partes = linea.split(",")
                    fechas.append(partes[0])
                    precipitaciones.append(float(partes[1]))
    except FileNotFoundError:
        print(f"Error: No se encontró el archivo '{nombre_archivo}'.")
        return [], np.array([])
    
    return fechas, np.array(precipitaciones)
def graficar_precipitacion(fechas, precipitacion):
    """Grafica las precipitaciones mediante matplotlib

    Args:
        Array de str fechas
        Array de float Precipitaciones
    """
    if len(fechas) == 0:
        print("No hay datos para graficar.")
        return

    fechas_convertidas = [date.fromisoformat(fecha) for fecha in fechas]
    fig = plt.figure(num="Precipitaciones",figsize=(13, 6))
    
    plt.plot(fechas_convertidas, precipitaciones, color="tab:orange", label="Promedio")

    plt.title(f"Precipitaciones")
    plt.xlabel("Fecha")
    plt.ylabel("Precipitaciones en mm")
    
    plt.legend()
    plt.tight_layout()
    plt.show()
if __name__ == "__main__":

    #Dias en los que llovio al menos 20mm ponerlos en consola
    fechas, precipitaciones = cargar_datos_csv("precipitacion_hermosillo_10_anios 1.csv")
    lluvia = np.where(precipitaciones >= 20)[0]
    if len(lluvia) > 0:
        print("Días en los que hubo precipitacion mayores o igual 20:")
        for dia in lluvia:
          print(f"Fecha: {fechas[dia]} | Precipitacion: {precipitaciones[dia]:10,.2f}") 
    #Dias precipitacion maxima
    print()
    precipitacion_maximo = np.max(precipitaciones)
    
    print(f"Precipitacion maxima: {precipitacion_maximo:10,.2f}mm\n")
    maximas = np.where(precipitaciones == precipitacion_maximo)[0]
    if len(maximas) > 0:
        print("Días en los que hubo precipitacion maxima:")
        for dia in maximas:
          print(f"Fecha: {fechas[dia]}") 
    graficar_precipitacion(fechas,precipitaciones)
