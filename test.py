from terminalowe import terminal
import curses
import sys

def errprint(*args, **kwargs):
    print(*args, file=sys.stderr, **kwargs)

def fun(stdscr):
    terminal(stdscr)
    for i in range(terminal.window_y-1):

        terminal.printline("", color=1, coord_y=i)
        errprint("i")

    terminal.printline("siema lol", align="center", color=1)

    terminal.printline("siema", coord_y=terminal.window_y-1, align="right", color=1, fill=False)
    terminal.printline("siema", coord_y=terminal.window_y-1, align="right", color=1, fill=False, margins=(0,10))
    stdscr.getch()


curses.wrapper(fun)

