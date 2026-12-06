puzzle = open('input', 'r')
raw_input = puzzle.readlines()
puzzle.close

nodes = {} # Dict of nodes and set of it's neighbours
node_locations = {} # Dict of nodes and list of location [x, y] with the grid center on 0,0

for r in raw_input:
    n = r.split("-")[0]
    l = r.split("-")[1].strip()
    l = l.split(",")
    l = set(l)
    nodes[n] = l

'''
Fuuuuuuuuuuuu nodes/graph/maps/something

nodes[]
node  neighbours
 v        v
{n: {o, p, q, r}}

node_locations[]
node  location
 v     v
{n, [x, y]}

Input list does not have a full set of nodes listed on the right but all nodes appear
if you look at the connected nodes on all the lines. Make a complete list of nodes,
use them as the keys in the nodes[] dict. Fill out all the nodes[] entries with the
set of all neighbours for each node.

Build a wall, make my CPU pay for it.

Make a list of lists grid[][]

Start at any corner put it at grid[0][0], follow any edge away from it, while placing
node IDs in grid[x][0], until reaching the width of the grid. Move down a row, find
the edge node that is below my first corner node, start atting node IDs to grid[][]
do the same for the rest of the row, repeat until all the nodes are placed on the grid.

0>1>2>3>4>5
          v
v---------/
6>7>8>9>0>A
.
.
.
U>V>W>X>Y>Z End

maybe don't be a twit, dont search through nodes that have already been mapped to the grid, seaching should get faster

Got the grid, now rotate/flip/translate to match some arbitraty orientation: the target points

Translate i, j: [x, y] > [x + i, y + j]

Horz flip: [x, y] > (x * - 1, y)
Vert flip x: [x, y] > (x, y * -1)

Rotate 90 CW:  [x, y] > [y, -x]
Rotate 180:    [x, y] > [-x, -y]
Rotate 270 CW: [x, y] > [-y, x]

for rotations(0, 90, 180, 720):
    for flips(0, 1, 2):
        rotate/flip nodes 1, 2, 3
            calc distance to target 1, 2, 3
                if 1, 2, 3 all have the same offset then the rotation and flip is correct
                offset is the final translation needed to find the puzzle point's location        
'''

missing_nodes = set()

for n in nodes.keys(): # Complete the list of nodes
    for m in nodes[n]:
        if m not in nodes.keys(): # Find nodes not listed in original data
            missing_nodes.add(m)

for n in missing_nodes: # Add missing nodes to nodes neighbour sets
    nodes[n] = set()

for n in nodes.keys(): # For each node
    for m in nodes.keys(): # Look for all connected nodes
        if n in nodes[m]:
            nodes[n].add(m) # Add connected node if found

# fml so many for loops

grid = [] # List of lists of node IDs
grid_size = int(len(nodes)**0.5) # Bold strategy, Cotton

search_list = list(nodes.keys()) # List of all nodes, remove entry when it is added to the grid

for n in search_list: # n is getting a workout, find a corner
    if len(nodes[n]) == 2: # Corners have 2 connections
        grid.append([n]) # Put node ID in grid[0][0]
        node_locations[n] = [0 - (grid_size // 2), 0 - (grid_size // 2)] # Offset for center on 0,0
        search_list.remove(n)
        break # Found a match, stop looking

# Find starting row
for n in range(grid_size - 1): # Itterate over width of array
    for m in search_list: # Only check nodes not already in the list
        if grid[0][n] in nodes[m] and len(nodes[m]) < 4: # If the ID is in nodes[m]'s set then it's a neighbour
            grid[0].append(m) # Put m's ID next n's ID
            node_locations[m] = [n + 1 - (grid_size // 2), 0 - (grid_size // 2)] # Offset for center on 0,0
            search_list.remove(m) # Remove m from the search 
            break # Found a match, stop looking

# Find remaining rows
for n in range(1, grid_size): # Start at the next row down
    grid.append([]) # Moved down a row, add a new 'line' to the grid
    for m in range(grid_size): # Move across that row
        for o in search_list: # Check remaining list for matches
            if grid[n-1][m] in nodes[o]: # When a node ID shows up in the search list it's next in the row
                grid[n].append(o) # Add the ID to the grid
                node_locations[o] = [m - (grid_size // 2), n - (grid_size // 2)] # Offset for center on 0,0
                search_list.remove(o) # Remove the ID from the search list

def spin(v, x, y): # Spins x,y around point 0,0. v = 0-none, 1-90, 2-180, 3-270
    match v:
        case 0:
            nx = x
            ny = y
        case 1:
            nx = y
            ny = -x
        case 2:
            nx = -x
            ny = -y
        case 3:
            nx = -y
            ny = x
    return [nx,ny]

def flip(v, x, y): # Flip x,y across x=0 or y=0. v = 0-none, 1-horz flip, 2-vert flip
    match v:
        case 0:
            nx = x
            ny = y
        case 1:
            nx = x * -1
            ny = y
        case 2:
            nx = x
            ny = y * -1
    return [nx, ny]

target = {} # Target points, trying to get my grid into this orientation and translation
target["1"] = [47, 30]
target["2"] = [29, 59]
target["3"] = [56, 35]

for r in range(4): # So lazy, so ugly, y u no math?
    rotated_1 = spin(r, node_locations["1"][0], node_locations["1"][1]) # Rotate points 1, 2, 3
    rotated_2 = spin(r, node_locations["2"][0], node_locations["2"][1])
    rotated_3 = spin(r, node_locations["3"][0], node_locations["3"][1])
    for f in range(3):
        flipped_1 = flip(f, rotated_1[0], rotated_1[1]) # Flip points 1, 2, 3
        flipped_2 = flip(f, rotated_2[0], rotated_2[1])
        flipped_3 = flip(f, rotated_3[0], rotated_3[1])
        dx1 = target["1"][0] - flipped_1[0] # Calc the displacement from target points
        dy1 = target["1"][1] - flipped_1[1]

        dx2 = target["2"][0] - flipped_2[0]
        dy2 = target["2"][1] - flipped_2[1]

        dx3 = target["3"][0] - flipped_3[0]
        dy3 = target["3"][1] - flipped_3[1]
        # If all 3 points have the same displacement the rotation/flip is correct
        if dx1 == dx2 and dx2 == dx3 and dy1 == dy2 and dy2 == dy3:
            break # got it, gtfo, r and f tell us how to orient the puzzle solution point
    if dx1 == dx2 and dx2 == dx3 and dy1 == dy2 and dy2 == dy3:
        break # continue gtfoing, we need r and f
    
rotated = spin(r, node_locations["2026"][0], node_locations["2026"][1]) # Rotate the puzzle point by the last r
flipped = flip(f, rotated[0], rotated[1]) # FLip the puzzle point by the last f
print(flipped[0] + dx1, flipped[1] + dy1) # Translate the puzzle point, go have a beer
