import pygame as pg
import numpy as np
pg.init()
screen = pg.display.set_mode(450,450)
pg.display.set_caption("GATO")
gameover= False
turn= 0
clock = pg.time.Clock()
matrix : np.typing.Array2D[] = np.empty((3,3),object)

for x in range(3):
    for y in range(3):
        matrix[x,y] =tk.Button(mainFrame, text="AEAEAEAEAE")
        matrix[x,y].grid(row=x,column=y)
while not gameover:
    for event in pg.event.get():
        if event.type == pg.QUIT:
            gameover = True
pg.quit