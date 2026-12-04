puzzle = open('input', 'r')
raw_input = puzzle.readlines()
puzzle.close

grid = []

for r in raw_input:
    grid.append(r.strip())
    

'''
Don't be an idiot, grid[y][x] because list of strings

Scan grid starting at 0,0 stop at w-1 and h-1 (stay inbounds) look for a #
    From each point look outward evenly x,y -> x+n, x,y+n, x+n, y+n until you hit an edge
        If the 3 new points contain an # then total+=1
'''

total = 0
height = len(grid)
width = len(grid[0])
n = 1 # Size of square to check

for y in range(height - 1):
    for x in range(width - 1):
        while (y + n) <= height - 1 and (x + n) <= width - 1: # Check from starting cell to edge of grid
            if (grid[y][x] == "#") and (grid[y + n][x] == "#") and (grid[y][x + n] == "#") and (grid[y + n][x + n] == "#"):
                total += 1
            n += 1 # Dumbass, n =+ 1 infinite loop. n += 1 increment n.
        n = 1
        
print(total)
