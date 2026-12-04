puzzle = open('input', 'r')
raw_input = puzzle.readlines()
puzzle.close

grid = []

for r in raw_input:
    grid.append(r.strip())

'''
Don't be an idiot, grid[y][x] because list of strings
        
Rotated squares, wtf
Scan grid starting at 0,0 stop at w-1 and h-1 (stay inbounds) look for a #
    Corners are 01
                32
                
    Increase size until square would fall off the bottom edge of the grid
    r is a rotaion index kinda thing, incr r until r = s - 1
    Check the remaining 3 corners
    1 x + s - r         y + m
    2 x + s - r - r     y + s
    3 x - r             y + s - m

    It's possible for 1 an 3 to fall outside the grid, check for that

    For size 1 square r = 0
    01
    32
    
    For size 2 square r = 0, 1
    0.1     .0.
    ...     3.1
    3.2     .2.

    For size 3 square r = 0, 1, 2
    #..#    .#..    ..#.
    ....    ...#    #...
    ....    #...    ...#
    #..#    ..#.    .#..

    For size 4 square r = 0, 1, 2, 3
    #...#   .#...   ..#..   ...#.
    .....   ....#   .....   #....
    .....   .....   #...#   .....
    .....   #....   .....   ....#
    #...#   ...#.   ..#..   .#...       
'''

total = 0
height = len(grid)
width = len(grid[0])
s = 1 # Size of square to check
m = 0 # Rotation index thingy

for y in range(height - 1):
    for x in range(width - 1):
        if grid[y][x] == "#": # If you hit a # start looking for squares
            r = 0 # Reset the rotation index
            while s < height - y: # Don't fall off the bottom edge
                while r < s: # Don't rotate back to rectilinear
                    if (x - m) > -1 and (x + s - m) < width: # Check that 1 ane inbounds
                        if (grid[y + m][x + s - m] == "#") and (grid[y + s][x + s - r - m] == "#") and (grid[y + s - m][x - m] == "#"): # Check corners 1, 2, 3 for a #
                            total += 1
                    r += 1 # Check next rotation
                s += 1 # Check larger square
                r = 0 # Resetrotation inex
        s = 1 # New starting point, reset size
        
print(total)
