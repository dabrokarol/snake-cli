# class with a snake, 
# requires to be initialized and maybe in future 
# will be used to create more than one object

class snek:
    def __init__(self, maparr, snekarr=[], dir="WEST") -> None:
        self.tail = snekarr
        self.dir = dir
        # it's a reference to map from gamemap and somehow works
        # TODO: should it be changed to a getter from map module?
        self.map = maparr 

    # return how many points to add, -1 means losing
    def checkmap(self, head):
        x, y = head

        # print(head, self.map[y][x])

        #TODO: check if map is passed as copy or by reference
        if self.map[y][x] > 0:
            #everything over zero is obstacle, under zero are apples
            return -1
        elif self.map[y][x] < 0:
            return -self.map[y][x]
        else:
            return 0

    # moves snek one square forward
    def forward(self):
        head = self.tail[-1]

        dir = self.dir
        if dir == "EAST":
            head = (head[0] + 1, head[1])
        elif dir == "WEST":
            head = (head[0] - 1, head[1])
        elif dir == "NORTH":
            head = (head[0], head[1] - 1)
        elif dir == "SOUTH":
            head = (head[0], head[1] + 1)

        result = self.checkmap(head)
        
        if result == -1:
            return -1
        elif result > 0:
            self.tail.append(head)
            return result
        else:
            self.tail.append(head)
            # end of the tail moves
            self.tail.pop(0)
            return 0
        
    def changedirection(self, direction):
        if direction == "EAST":
            if self.dir != "WEST":
                self.dir = direction
        elif direction == "WEST":
            if self.dir != "EAST":
                self.dir = direction
        elif direction == "NORTH":
            if self.dir != "SOUTH":
                self.dir = direction
        elif direction == "SOUTH":
            if self.dir != "NORTH":
                self.dir = direction
        else:
            print("wrong direction")



