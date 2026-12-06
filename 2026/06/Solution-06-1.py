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

nodes: dict of sets. Key is node number, set is all connected nodes to that node

{n: {o, p, q, r}}

n   - Node
0-r - Connected nodes

Input does not give complete list of connected nodes, but all connections are present.
Make complete listof nodes
After nodes dict is set up go through and make a complete set of connections for each node.
???
Start at any corner (2 connetions)
Find an edge (all the 3 connection nodes forward the corner)
Find each adjoining row until grid is complete (start at the precvious corner, look for connecting nodes up and back)
find center

0>1>2>3>4>5
^ ^ ^ ^ ^ ^
6>7>8>9>0>A
...
^ ^ ^ ^ ^ ^
U>V>W>X>Y>Z End

maybe don't be a twit, dont search through nodes that have already been mapped to the grid, seaching should get faster
'''

missing_nodes = set()

for n in nodes.keys():
    for m in nodes[n]:
        if m not in nodes.keys(): # Find nodes not listed in original data
            missing_nodes.add(m)

for n in missing_nodes: # Add missing nodes to node list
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
    grid.append([])
    for m in range(grid_size): # Move across that row
        for o in search_list: # Check remaining list for matches
            if grid[n-1][m] in nodes[o]: # When a node ID shows up in the search list it's next in the row
                grid[n].append(o) # Add the ID to the grid
                search_list.remove(o) # Remove the ID from the search list

print(grid[grid_size//2][grid_size//2]) # OMFG it worked
