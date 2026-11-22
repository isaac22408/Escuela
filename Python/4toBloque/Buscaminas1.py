import tkinter as tk
from tkinter import messagebox
import random

tamano= 8
Nminas= 10

class Buscaminas:
    def __init__(self, ventana):
        self.ventana= ventana
        self.ventana.title("Buscaminas")
        self.botones= []
        self.nuevo_juego()

    def nuevo_juego(self):
        self.minas= [[False for _ in range(tamano)] for _ in range(tamano)]
        self.reveladas= [[False for _ in range(tamano)] for _ in range(tamano)]
        self.banderas= [[False for _ in range(tamano)] for _ in range(tamano)]
        self.terminado= False
        self.iniciado= False
        self.cantidad_reveladas= 0

        for widget in self.ventana.winfo_children():
            widget.destroy()

        tk.Label(self.ventana, text="BUSCAMINAS", font=("Arial", 16, "bold")).pack(pady=5)
        self.estado= tk.Label(self.ventana, text=f"Minas: {Nminas}")
        self.estado.pack(pady=3)

        marco= tk.Frame(self.ventana)
        marco.pack(padx=8, pady=8)

        self.botones= []
        for fila in range(tamano):
            fila_botones= []
            for columna in range(tamano):
                boton= tk.Button(
                    marco, text="", width=3, height=1,
                    command=lambda f=fila, c=columna: self.revelar(f, c)
                )
                boton.grid(row=fila, column=columna, padx=1, pady=1)
                boton.bind(
                    "<Button-3>",
                    lambda evento, f=fila, c=columna: self.marcar(f, c)
                )
                fila_botones.append(boton)
            self.botones.append(fila_botones)

        tk.Button(self.ventana, text="Nuevo juego", command=self.nuevo_juego).pack(pady=5)
        tk.Label(self.ventana, text="Clic izquierdo: revelar | Clic derecho: bandera").pack(pady=5)

    def colocar_minas(self, fila_segura, columna_segura):
        posiciones= [
            (f, c)
            for f in range(tamano)
            for c in range(tamano)
            if (f, c) != (fila_segura, columna_segura)
        ]
        for fila, columna in random.sample(posiciones, Nminas):
            self.minas[fila][columna] = True
        self.iniciado= True

    def contar_minas(self, fila, columna):
        total= 0
        for df in (-1, 0, 1):
            for dc in (-1, 0, 1):
                f= fila + df
                c= columna + dc
                if 0 <= f < tamano and 0 <= c < tamano:
                    if self.minas[f][c]:
                        total += 1
        return total

    def revelar(self, fila, columna):
        if self.terminado or self.reveladas[fila][columna] or self.banderas[fila][columna]:
            return

        if not self.iniciado:
            self.colocar_minas(fila, columna)

        if self.minas[fila][columna]:
            self.botones[fila][columna].config(text="M", bg="tomato", state="disabled")
            self.terminar(False)
            return

        self.revelar_area(fila, columna)
        if self.cantidad_reveladas == tamano * tamano - Nminas:
            self.terminar(True)

    def revelar_area(self, fila, columna):
        if not (0 <= fila < tamano and 0 <= columna < tamano):
            return
        if self.reveladas[fila][columna] or self.banderas[fila][columna]:
            return
        if self.minas[fila][columna]:
            return

        self.reveladas[fila][columna] = True
        self.cantidad_reveladas += 1
        cantidad= self.contar_minas(fila, columna)
        boton= self.botones[fila][columna]

        if cantidad == 0:
            boton.config(text="", bg="lightgray", relief="sunken", state="disabled")
            for df in (-1, 0, 1):
                for dc in (-1, 0, 1):
                    if df != 0 or dc != 0:
                        self.revelar_area(fila + df, columna + dc)
        else:
            boton.config(text=str(cantidad), bg="lightgray", relief="sunken", state="disabled")

    def marcar(self, fila, columna):
        if self.terminado or self.reveladas[fila][columna]:
            return "break"

        self.banderas[fila][columna] = not self.banderas[fila][columna]
        if self.banderas[fila][columna]:
            self.botones[fila][columna].config(text="F", fg="red")
        else:
            self.botones[fila][columna].config(text="", fg="black")

        total= sum(sum(fila) for fila in self.banderas)
        self.estado.config(text=f"Minas: {Nminas - total}")
        return "break"

    def terminar(self, gano):
        self.terminado= True

        for fila in range(tamano):
            for columna in range(tamano):
                if self.minas[fila][columna]:
                    self.botones[fila][columna].config(text="M", bg="tomato")
                self.botones[fila][columna].config(state="disabled")

        if gano:
            self.estado.config(text="¡Ganaste!")
            messagebox.showinfo("Buscaminas", "¡Ganaste! Encontraste todas las casillas seguras.")
        else:
            self.estado.config(text="Perdiste")
            messagebox.showinfo("Buscaminas", "¡Encontraste una mina! Intenta otra vez.")


if __name__ == "__main__":
    ventana= tk.Tk()
    juego= Buscaminas(ventana)
    ventana.mainloop()
