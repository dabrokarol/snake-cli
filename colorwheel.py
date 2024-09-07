# additional, not required program, used to detemine colors in current terminal
# it works in new ubuntu versions, that's all I know

from curses import *


def main(stdscr):
    for i in range(256):
        # id, foreground, background, 
                             # id=0 is not allowed to modify
        init_pair(i+1, i, 0) 
    for i in range(256):
        stdscr.addstr(str(i) + '..', color_pair(i+1))
    
    stdscr.refresh()

    # for i in range(256):
    #     init_pair(i+1,0,i)
    # for i in range(256):
    #     stdscr.addstr(str(i) + ' ', color_pair(i))
    # stdscr.refresh()

    stdscr.getch()
wrapper(main)