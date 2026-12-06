puzzle = open('input', 'r')
raw_input = puzzle.readlines()
puzzle.close

nodes = {}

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
'''

missing_nodes = set()

for n in nodes.keys(): # Complete the list of nodes
    for m in nodes[n]:
        if m not in nodes.keys(): # Find nodes not listed in original data
            missing_nodes.add(m)

for n in missing_nodes: # Add missing nodes to node list
    nodes[n] = set()

for n in nodes.keys(): # For each node complete the set of connected nodes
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
        search_list.remove(n)
        break

# Find starting row
for n in range(grid_size - 1): # Itterate over width of array
    for m in search_list: # Only check nodes not already in the list
        if grid[0][n] in nodes[m] and len(nodes[m]) < 4: # If the ID is in nodes[m]'s set then it's a neighbour
            grid[0].append(m) # Put m's ID next n's ID
            search_list.remove(m) # Remove m from the search
            break

# Find remaining rows
for n in range(1, grid_size): # Start at the next row down
    grid.append([]) # Moved down a row, add a new 'line' to the grid
    for m in range(grid_size): # Move across the row
        for o in search_list: # Check remaining list for matches
            if grid[n-1][m] in nodes[o]: # When a node ID shows up in the search list it's next in the row
                grid[n].append(o) # Add the ID to the grid
                search_list.remove(o) # Remove the ID from the search list

print(grid[grid_size//2][grid_size//2]) # OMFG it worked
