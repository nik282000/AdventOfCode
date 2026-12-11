puzzle = open('input', 'r')
raw_input = puzzle.readlines()
puzzle.close

instructions = []
for r in raw_input:
    instructions.append(r.strip())

'''
Built an interpreter

Instructions 
acc = acc + X
acc = X - acc

^ Conditionals could be appended
v Conditionals

if acc < Y
if acc > Y

acc = (instruction) (optional conditional)
'''

def evaluator(a, i): # Take in the accumulator value and an instruction string
    inst = i.split()
    if "<" in i and int(inst[8]) <= a: # If acc greater than value, don't exec
        return a           
    if ">" in i and int(inst[8]) >= a: # If acc less than vlaue, dont exec
        return a

    # No conditionals or condions are satisfied
    if inst[3] == "+":
        a = a + int(inst[4])
    if inst[3] == "-":
        a = int(inst[2]) - a
    return a

acc = 2026
for i in instructions:
    acc = evaluator(acc, i)

print(acc)
