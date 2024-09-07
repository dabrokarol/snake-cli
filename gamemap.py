# this module manages game map in a numerical sense
# it stores all data required for a game to play (map an objects on it)

import numpy as np
import random

from terminalowe import terminal

square_size = 30
squares_x = 25
squares_y = 15

maparr = np.zeros(shape=(squares_y+2, squares_x+2))
obstacles = [(10,10),(11,10),(9,10), (20,10)]
snek = [(15,10),(16,10),(17,10),(17,11),(17,12)] #head at the end
japko = (20,15)
points = 0


def zrob_japko():
    while True:
        x = random.randint(1,squares_x)
        y = random.randint(1,squares_y)
        if maparr[y][x] == 0:
            global japko
            japko = (x,y)
            break

def update_map(obstacles=obstacles, snek=snek):
    maparr.fill(0)
    for i in range(0, squares_y+2):
        if i == 0 or i == squares_y+1:
            maparr[i] = np.ones(len(maparr[i]))
        else:
            maparr[i][0] = 1
            maparr[i][squares_x+1] = 1

    for ob in obstacles:
        x,y = ob
        if x > squares_x or y > squares_y:
            print("object index out of array")
            continue
        maparr[y][x] = 1

    #japko
    x,y = japko
    maparr[y][x] = -1
    
    for sn in snek:
        x,y = sn
        if x > squares_x or y > squares_y:
            print("object index out of array")
            continue
        maparr[y][x] = 3
        if sn == snek[-1]:
            maparr[y][x] = 4
    

def print_map():
    for row in maparr:
        padl, padr = terminal.paddings(' '*((squares_x+2)*2))
        terminal.printstr(' '*padl)
        for a in row:
            if a == 0:
                terminal.printstr(". ", color=1)
            elif a == 1:
                terminal.printstr('# ', color=1)
            elif a == -1: #japko
                terminal.printstr('PP', color=2)
            elif a == 3: #snek
                terminal.printstr('//', color=3)
            elif a == 4: #head
                terminal.printstr('OO', color=4)
            else:
                terminal.printstr('||', color=1)
        terminal.printstr(' '*padr)




def print_window(lost = False):
    terminal.clear()
    terminal.printline("snek v 0.2", 0, "right")
    terminal.printline(f"dim: {squares_x}x{squares_y}", 0, "right")
    terminal.y -= 2
    terminal.printline(f"punkty: {points}", 1, "center", fill=False)
    terminal.printline(fill = False)
    print_map()

    if lost:
        terminal.printline("Przegrales!!", 1, "center",coord_y=14)
        terminal.printline("Przegrales!!", 2, "center",coord_y=15)
        terminal.printline("Przegrales!!", 3, "center",coord_y=16)

    
    terminal.window().refresh()


# fun way of printing colors
# print('\x1b[2;34;40m' + ". " + '\x1b[0m', end="")