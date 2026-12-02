puzzle = open('input', 'r')
instructions = puzzle.readline().strip()
puzzle.close

'''
Order of points: roygbv
                 012345

Optimzing for longest path, starting from r
rvbgyo
'''

key = {"r":0, "o":1, "y":2, "g":3, "b":4, "v":5}
current = "r"
counts = []
total = 0

counts.append(instructions.count("r")) # L
counts.append(instructions.count("v")) # A
counts.append(instructions.count("b")) # Z
counts.append(instructions.count("g")) # Y
counts.append(instructions.count("y"))
counts.append(instructions.count("o"))

instructions = "r" * counts[0] + "v" * counts[1] + "b" * counts[2] + "g" * counts[3] + "y" * counts[4] + "o" * counts[5] # LAZY

for i in range(len(instructions)):
    delta = key[instructions[i]] - key[current]
    if delta < 1:
        delta += 6
    total += delta
    current = instructions[i]

print(total)
