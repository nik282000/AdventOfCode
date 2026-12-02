puzzle = open('input', 'r')
instructions = puzzle.readline().strip()
puzzle.close

'''
Order of points: roygbv
                 012345

example: obbvb

r>o 1-0 = 1
o>b 4-1 = 3
b>b 4-4 = 0 *should be 6
b>v 5-4 = 1
v>b 4-5 = -1 *should be 5

if d < 1 then d +=6
'''

key = {"r":0, "o":1, "y":2, "g":3, "b":4, "v":5}
current = "r"
total = 0

for i in range(len(instructions)):
    delta = key[instructions[i]] - key[current]
    if delta < 1:
        delta += 6
    total += delta
    current = instructions[i]

print(total)
