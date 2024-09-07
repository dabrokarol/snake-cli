import os
import curses 

class terminal():

    @classmethod
    def __init__(cls, stdscr):
        cls.stdscr = stdscr
        cls.window_x = curses.COLS
        cls.window_y = curses.LINES # TODO: make it work in the last line
        cls.y = 0 # current row
        cls.x = 0 # current column

        curses.init_pair(1,15,17) #default
        curses.init_pair(2,160,196) #appl
        curses.init_pair(3,84,82) #snake tail
        curses.init_pair(4,35,29) #snake head

        stdscr.clear()
        curses.noecho()
        curses.cbreak()
        stdscr.nodelay(1)
        stdscr.keypad(True)

    @classmethod
    def cprint(cls,string, params=(0,0,0), end="\n"):
        p1, p2, p3 = params
        print(f'\x1b[{p1};{p2};{p3}m'+string+'\x1b[0m', end="\n")

    @classmethod
    def paddings(cls, string):
        padl = (cls.window_x - len(string)) // 2
        padr = cls.window_x - len(string) - padl
        return (padl, padr)

    @classmethod
    def printline(cls, string="", color=0, align="left", fill=True, 
                    margins=(0,0), coord_y=None):
        
        #adding margins
        string = margins[0]*' ' + string + margins[1]*' '

        winx = cls.window_x
        l = len(string)
        #calculate paddings
        padl, padr = 0,0
        if align == "left":
            padl = 0
            padr = winx - l
        elif align == "center":
            padl, padr = cls.paddings(string)
        elif align == "right":
            padr = 00
            padl = winx - l
        else:
            padr, padl = 0
        

        # if coords are not explicitly given,
        # use current line, increment it by 1 afterwise
        y = coord_y 
        if y is None:
            y = cls.get_y()
            cls.next_y()

        #special weird case
        if y == cls.window_y-1:
            if fill == True:
                string = padl*' '+string+padr*' '
                cls.stdscr.insstr(y,0,string,curses.color_pair(color))
            if fill == False:
                if padl + l >= cls.window_x:
                    cls.stdscr.insstr(y, padl, string,curses.color_pair(color))
                else:
                    cls.stdscr.addstr(y, padl, string,curses.color_pair(color))
                
        # normal case
        else:
            if padl + l > cls.window_x:
                0 / 0
            addstr = cls.stdscr.addstr
            addstr(y, padl, string, curses.color_pair(color))
            if fill == True:
                if padl > 0:
                    addstr(y, 0,' '*padl,curses.color_pair(color))
                if padr > 0:
                    addstr(y, padl+l,' '*padr,curses.color_pair(color))
    @classmethod
    def next_coord(cls, len):
        cls.x += len
        if(cls.x >= cls.window_x):
            cls.x = cls.x - cls.window_x
            cls.y += 1
    @classmethod
    def get_y(cls):
        if cls.x > 0:
            cls.next_y()
        y = cls.y

        return y % cls.window_y
    @classmethod
    def next_y(cls):
        cls.y += 1
        cls.y = cls.y % cls.window_y
        return cls.y
    @classmethod
    def set_cursor(cls, coords):
        y, x = coords
        cls.y = y
        cls.x = x


    @classmethod
    def printstr(cls, string, color=0, coords=None):
        if coords is not None:
            y, x = coords
        else:
            y = cls.y
            x = cls.x
            cls.next_coord(len(string))
            
        cls.stdscr.addstr(y, x, string, curses.color_pair(color))

    @classmethod
    def window(cls):
        return cls.stdscr
    
    @classmethod
    def clear(cls):
        cls.y = 0
        cls.x = 0
        cls.stdscr.clear()

    ######################
    # Input
    @classmethod
    def getkey(cls):
        try:
            return cls.stdscr.getkey()
        except:
            return ""
        