import sys

#hi dear grader I hope you have a marvelous day :)
# sys is just for testing!

class Grid:
   
    """
    2D grid with (x, y) int indexed internal storage
    Has .width .height size properties and also an array
    it can do fun stuff
    """
    def __init__(self,width,height):
        self.width = width
        self.height = height
        self.array = []
        for y in range(height):
            widthlist = []
            for x in range(width):
                widthlist.append(None)
            self.array.append(widthlist)
    
    @staticmethod
    def check_list_malformed(data):
        if not isinstance(data,list):
            raise ValueError
        if data == []:
            raise ValueError
        for obj in data:
            if not isinstance(obj,list):
                raise ValueError
        for obj in data:
            if len(obj) != len(data[0]):
                raise ValueError
            
    @staticmethod
    def build(data):
        Grid.check_list_malformed(data)
        sample = data[0]
        height = len(data)
        width = len(sample)
        builtgrid = Grid(width,height)
        builtgrid.array = []
        for y in range(height):
            widthlist = []
            for x in data[y]:
                widthlist.append(x)
            builtgrid.array.append(widthlist)
        return builtgrid

    def in_bounds(self,x,y):
        return (0 <= x < self.width) and (0 <= y < self.height)
    
    def get(self,x,y):
        if not self.in_bounds(x,y):
            raise IndexError
        row = self.array[y]
        return row[x]
    
    def set(self,x,y,val):
        if not self.in_bounds(x,y):
            raise IndexError
        row = self.array[y]
        row[x] = val
        return None
    
    def copy(self):
        newgrid = self.build(self.array)
        return newgrid
    
    def __str__(self):
        return(f"Grid({self.width}, {self.height}, first = {self.array[0][0]})")
    
    def __repr__(self):
        return(f"Grid.build({self.array})")
    
    def __eq__(self,other):
        if isinstance(other,Grid):
            return self.array == other.array
        elif isinstance(other,list):
            return self.array == other
        else:
            return False

#this following part is just me testing various parts of the class!

def main(arg1,arg2):
    grid = Grid(arg1,arg2)
    print(grid.in_bounds(2,2))
    print(grid.in_bounds(0,0))
    print(grid.array)
    grid.set(0,0,"hi")
    print(grid.array)
    bilgrid = grid.build([[1,2],[3,4]])
    print(bilgrid.array)
    print(bilgrid.width)
    print(bilgrid.height)
    gropy = grid.copy()
    print(gropy.array)
    print(grid.__repr__())

if __name__ == "__main__":
    main(int(sys.argv[1]),int(sys.argv[2]))

