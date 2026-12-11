puzzle = open('input', 'r')
raw_input = puzzle.readlines()
puzzle.close

world = []

# Tricky, input file doesnt have a trailing \n, not POSIX compliant :O
# But there's no empty line to deal with at the end so, meh
for r in raw_input:
    world.append(list(r.strip())) 

'''
Store input as list of lists, n = tile type:
world[y][x] = [[t, t, ...], ...]
t = str
#
.
|
-
F
7
L
J

Tile
|   Description
|   |           Print Time
v   v           |
.   Unknown     |
#   Blocked     V
|   Vertical    2ms
-   Horizontal  3ms
F   Rgt->Dn     5ms
7   Lft->Dn     7ms
L   Rgt->Up     11ms
J   Lft->Up     13ms

Tile property lookup dict, can you connect next tile:
           0  1  2  3
tile[t] = {a, b, c, d}
a-d = boolean
a - up conection
b - rt connection
c - dn connection
d - lf connection

Unknown, treat as open?:
 1
1.1
 1

Blocked have no connetions:
 0
0#0
 0

Straight Lines, 2 conections:
 1   0
0|0 1-1
 1   0

Corners, 2 connections:
 0   0   1   1
0F1 170 0L1 1J0
 1   1   0   0

Replace all possible unknown tiles with printable tiles.
'''

tile = {} #  0-up   1-rgt  2-dn   3-lft
tile["#"] = [False, False, False, False]
tile["."] = [True, True, True, True]
tile["|"] = [True, False, True, False]
tile["-"] = [False, True, False, True]
tile["F"] = [False, True, True, False]
tile["7"] = [False, False, True, True]
tile["L"] = [True, True, False, False]
tile["J"] = [True, False, False, True]

times = {}
times["|"] = 2
times["-"] = 3
times["F"] = 5
times["7"] = 7
times["L"] = 11
times["J"] = 13

def remaining_damage(): # How many .s are left
    c = 0
    for w in world:
        c = c + w.count(".")
    return c

def draw_world():
    for w in world:
        for ww in w:
            print(ww, end="")
        print("")
        
def neighbour_lookup(x, y): # Return connection state of neighbouts and list of neighbours
    # conn up    rg     dn     lf      up   rg    dn    lf   list of tiles
    n = [False, False, False, False],[None, None, None, None] # Init neighbour info

    # Check the left and right neighbours
    if x == 0: # Check for edges
        n[0][1] = tile[world[y][x+1]][3] # Check left of right neighbour
        n[1][1] = world[y][x+1]
    elif x == width - 1:
        n[0][3] = tile[world[y][x-1]][1] # Check right of left neighbour
        n[1][3] = world[y][x-1]
    else: # No edges, check left and right
        n[0][1] = tile[world[y][x+1]][3] # Check left of right neighbour
        n[0][3] = tile[world[y][x-1]][1] # Check right of left neighbour
        n[1][1] = world[y][x+1]
        n[1][3] = world[y][x-1]
        
    # Check the up and down neighbours
    if y == 0: # Check for edges
        n[0][2] = tile[world[y+1][x]][0] # Check top of down neighbour
        n[1][2] = world[y+1][x]
    elif y == height - 1:
        n[0][0] = tile[world[y-1][x]][2] # Check bottom of top neighbour
        n[1][0] = world[y-1][x]
    else: # No edges, check up and down
        n[0][2] = tile[world[y+1][x]][0] # Check top of down neighbour
        n[0][0] = tile[world[y-1][x]][2] # Check bottom of top neighbour
        n[1][2] = world[y+1][x]
        n[1][0] = world[y-1][x]
    return n

def matcher(n): # Takes array of neighbours [T/F, T/F, T/F, T/F] returns a tile | - F 7 L J
    t = list(tile.keys())[list(tile.values()).index(n)] # Yay, stackoverflow
    return t

width = len(world[0])
height = len(world)

draw_world()
print(f"Remaining:{remaining_damage()} Width:{width} Height:{height}")

last_count = remaining_damage()

while True: # Oh yeah, this again
    for y in range(len(world)): # Loop over whole world
        for x in range(len(world[y])):
            neighbours = [False, False, False, False],[] # Neighbours connections 0-up 1-rt 2-dn 3-lf, [list of tiles]
            if world[y][x] == ".": # Check for . tile
                neighbours = neighbour_lookup(x, y) # Populate the neighbour's connections

            if neighbours[0].count(True) > 2: # 3 or 4 potential matches, need to remove some ambiguity
                if neighbours[1].count(".") > 0: # Remove .s from list of connecting directions
                    for i in range(4):
                        if neighbours[1][i] == ".": # Set all .s to false
                            neighbours[0][i] = False
                    pass
            if neighbours[0].count(True) == 2: # If exacly 2 neighbours have True connectors swap . for the appropriate tile
                new_tile = matcher(neighbours[0])
                world[y][x] = new_tile
            else:
                pass
    
    draw_world()
    print(f"Remaining:{remaining_damage()}\n")    
    if last_count == remaining_damage(): # Didn't find any new tiles to swap, we're done
        print("Done")
        break
    
    last_count = remaining_damage() # Set up for next pass

'''   
Holy crap, now I have to count this up or something?
Per tile print time * (1 + y*1 + x*1000)
'''

print_time = 0

for y in range(len(world)):
    for x in range(len(world[y])):
        if world[y][x] != "#" and world[y][x] != ".":
            print_time = print_time + ((1 + (y * 1) + (x * 1000)) * times[world[y][x]])

print(print_time)
