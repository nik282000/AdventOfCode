puzzle = open('input', 'r')
raw_input = puzzle.readlines()
puzzle.close

'''
Teach python how to solve word problems, fml

Keywords

A is at x,y
A is x,y from B
A is between B and C
SHOVEL

Make a dict of instructions

Point to be located
 |  Instruction type (is at, is from, is between)
 |  |   Instruction data (aboslulte/relative coord, reference points)
 v  v   v
A: [I, D1, D2, ...]

A is at x,y
A: [at, x, y]

A is x,y from B
A: [from, b, x, y]

A is between B and C
A: [betw, B, C]

Sort out useless instructions? Find the shovel instruction, work backwards until findng all
the required "at" instructions to reference the instuctions inbetween. (This sound recurssive-y)
'''

def evaluator(i):
    match instructions[i][0]:
        case "at":
            print('at instruction', i, instructions[i])
            nx = instructions[i][1]
            ny = instructions[i][2]
            print(i, instructions[i], "result:", nx, ny)
            return nx, ny
        case "from":
            print('from instruction', i, instructions[i])
            ref = evaluator(instructions[i][1])
            nx = instructions[i][2] + ref[0]
            ny = instructions[i][3] + ref[1]
            print(i, instructions[i], "result:", nx, ny)
            return nx, ny
        case "betw":
            print('betw instruction', i, instructions[i])
            ref_1 = evaluator(instructions[i][1])
            ref_2 = evaluator(instructions[i][2])
            nx = (ref_1[0] + ref_2[0]) // 2
            ny = (ref_1[1] + ref_2[1]) // 2
            print(i, instructions[i], "result:", nx, ny)
            return nx, ny

instructions = {} # <-- This was dumb, there are more then one definitions for some points

for r in raw_input:
    line = r.strip().split()
    if "at" in line:
        instructions[line[0]] = ["at", int(line[3].split(",")[0]), int(line[3].split(",")[1])]
    if "from" in line:
        instructions[line[0]] = ["from", line[4], int(line[2].split(",")[0]), int(line[2].split(",")[1])]
    if "between" in line:
        instructions[line[0]] = ["betw", line[3], line[5]]

print(evaluator("SHOVEL"))
