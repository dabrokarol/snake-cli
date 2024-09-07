# it seems that to debug using prints it will be necessary to 
# write to a file
# TODO: make this file a module to write to a debug file 
# TODO: is it possible to print to another terminal window?

from terminalowe import terminal
import curses
import sys

def errprint(*args, **kwargs):
    print(*args, file=sys.stderr, **kwargs)

def fun(stdscr):
    terminal(stdscr)
    stdscr.nodelay(0)
    for i in range(terminal.window_y-1):

        terminal.printline()
        # errprint("i")

    terminal.printline("siema lol", align="center", color=1)

    terminal.printline("siema", coord_y=terminal.window_y-1, align="right", color=1, fill=False)
    terminal.printline("siema", coord_y=terminal.window_y-1, align="right", color=1, fill=False, margins=(0,10))
    stdscr.getch()


curses.wrapper(fun)

