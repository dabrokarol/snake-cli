# this module is used to run the whole simulation, it should not containt new 
# functions beside main and should rely on other modules

## libraries
import curses
import time
import numpy as np
# import pygame

## modules
import gamemap as gm
from waz import snek

def main(stdscr):
    gm.terminal(stdscr)
    snek1 = snek(maparr=gm.maparr, snekarr=gm.snek, dir="WEST")
    gm.update_map()


    def run(dt = 1, running = True, lost = False):
        while running:
            if not lost:
                result = snek1.forward()
                if result == -1:
                    lost = True
                elif result > 0:
                    gm.points += result
                    gm.zrob_japko()
                gm.snek = snek1.tail
                gm.update_map()
                gm.print_window(lost)

            for i in range(10):
                ch = gm.terminal.getkey()
                match ch:
                    case "q":
                        running = False
                        break
                    case "a":
                        snek1.changedirection("WEST")
                    case "w":
                        snek1.changedirection("NORTH")
                    case "s":
                        snek1.changedirection("SOUTH")
                    case "d":
                        snek1.changedirection("EAST")

                time.sleep(dt/10)

    run(dt=0.3)

    snek1.changedirection("NORTH")

    # advance(12, dt=0.2)



    stdscr.getch()
    # curses.endwin()

curses.wrapper(main)