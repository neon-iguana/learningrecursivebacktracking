from Grid import Grid


def load_grid(filename):
    listolists = []
    with open(filename,"r") as file:
        lines = file.readlines()
        for line in lines:
            linelist = []
            for char in line.strip():
                linelist.append(char)
            listolists.append(linelist)
    return listolists




def exists(grid, word):
    visited = []
    windex = 0
    grid = Grid.build(grid)
        
    def bestie(grid,word,x,y,windex):
        if windex == len(word):
            return True
        else:
            visited.append((x,y))
            for (a,b) in [(x,y-1),(x,y+1),(x-1,y),(x+1,y)]:
                if (a,b) not in visited and grid.in_bounds(a,b):
                    if grid.get(a,b) == word[windex]:
                        windex += 1
                        bestie(grid,word,a,b,windex)
            visited.remove((x,y))
            windex -= 1
        return False
    
    for y in range(grid.height):
        for x in range(grid.width):
            if grid.get(x,y) == word[0]:
                if bestie(grid,word,x,y,windex):
                    return True
    return False



    