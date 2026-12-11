puzzle = open('input', 'r')
raw_input = puzzle.readlines()
puzzle.close

mazes = [[]]

i = 0
for r in raw_input:
    if r.strip() == "":
        mazes.append([])
        i += 1
    else:
        mazes[i].append(list(r.strip()))

'''
Fuuuuuuuuuuuuuuuuuuuuuuu

There are several mazes in the input so split them up baed on the blank line between them.
      Maze number
      |  Maze y
      |  |  Maze z
      |  |  |    Maze data, char
      v  v  v    v
mazes[n][y][x] = k

@ Bot
. Clear Path
S Goal
# Wall

Directions
 0
3@1
 2

Make a damned navigator
Each maze has several robots "@", find them and make a list of their locations to use as staring points

Starting at an @ look for path.
    For each adjacent dot call the navigator again to search from that dot, included the direction to gethere, no backtracking
        when reaching an S
            return the direction you took to get here
        when reaching a dead end return a None
        if any of your sub-calls of navigator returns a direction
            prepend your direction and return that
        If all of your sub-calls of navigator returns None
            return None
        if more than one sub-call returns a direciton, wtf no.
            
'''

def draw_maze(m): # Draw a maze
    for y in mazes[m]:
        for x in y:
            print(x, end="")
        print("")
    print("")

#             Current map
#             |  Current location in map
#             |  |  |  Direction you moved to get to x,y (-1 for 0th step)
#             v  v  v  v
def navigator(m, x, y, d):
    neighbours = []
    prev_d = -1
    if d > -1: # 0th step was in no direction, all directions availble
        prev_d = (d + 2) % 4 # Convert the direction you were moving to the direction you came from. Were moving up, you came from down
    nx = [x,   x+1, x,   x-1] # Turns a direction number into the next step
    ny = [y-1, y,   y+1, y]

    urdl = "urdl" #urdl

    for i in range(4): # Check out the new neighbours
        neighbours.append(mazes[m][ny[i]][nx[i]]) # mazes[m][y][x] <--ahhh y before x again idiot
    
    mazes[m][y][x] = " " # Blank out path while traversing
    
    for i in range(4): # Check all 4 directions
        if i != prev_d: # Don't check where you just came from
            if neighbours[i] == ".": # If the parth is clear
                result = (navigator(m, nx[i], ny[i], i)) # Navigate in that direction
                if result is None: # If navigator returns None it never found S
                    pass
                else:
                    if d > -1: # For steps in a normal direction
                        return urdl[d] + result # Return this step's direction plus the navigator's result
                    else:
                        return result # Don't include the 0th step's -1 direction
            elif neighbours[i] == "S": # Found the S!
                return urdl[d] + urdl[i] # Return this step's direction and the direction of the S

def bot_finder(m): # Looks at map m and returns a list of [[x,y], ...] of bot locations
    bots = []
    for y in range(len(mazes[m])):
        for x in range(len(mazes[m][y])):
            if mazes[m][y][x] == "@":
                bots.append([x,y])
    return bots

bots_list = [] # Find the bots
for i in range(len(mazes)):
    bots_list.append(bot_finder(i))

totals = 1
sums = 0
for m in range(len(bots_list)): # For each map
    sums = 0
    for i in bots_list[m]: # For each bot in that map
        sums += len(navigator(m, i[0], i[1], -1)) # Add the number of steps to the map sum
    totals = totals * sums # Multiply the totals
print(totals) # OMFG it worked
