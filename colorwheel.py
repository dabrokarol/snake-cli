from curses import *


def main(stdscr):
    for i in range(256):
        init_pair(i+1,i,0)
    for i in range(256):
        stdscr.addstr(str(i) + ' ', color_pair(i+1))

    stdscr.addstr('\n')
    stdscr.refresh()

    # for i in range(256):
    #     init_pair(i+1,0,i)
    # for i in range(256):
    #     stdscr.addstr(str(i) + ' ', color_pair(i))
    # stdscr.refresh()

    stdscr.getch()
wrapper(main)