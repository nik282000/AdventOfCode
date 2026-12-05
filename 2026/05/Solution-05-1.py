puzzle = open('input', 'r')
buttons = puzzle.readline().split()
puzzle.close

for b in range(len(buttons)):
    buttons[b] = buttons[b].strip(']').strip('[')

'''
[A]     Append A to right of current value.
        If value == 0 then value = A

[*A]    Value = Value * A

[/A]    Value // A

[A->B]  Convert Int to list, replace all A with B, convert to Int

[oct]   Convert Int(decimal) into Int(Octal). Treat new digits as Int(Decimal)

[bksp]  Remove rightmost digit. If len(value) == 1 then change last digit to 0

Make a set of all reached values, no duplicates.
Keep current working value as str, change to int when doing math or adding value to set.

Sweep over all single presses -> dual presses -> triple presses
    Add final value to set
'''

def evaluator(i, v): # Take instruction and value (as a string), return new_value (as a string)
    if len(i) == 1: #Single digit
        if v == "0": # Special case for 0
            new_value = i
        else: # Append A
            new_value = v + i
    elif "*" in i: # Multiply by A
        new_value = str(int(i[1]) * int(v))
    elif "/" in i: # Int divide by A
        new_value = str(int(v) // int(i[1]))
    elif "->" in i: # Replace Bs wit As
        new_value = v.replace(i[0], i[-1])
    elif i == "oct": # Convert to octal
        new_value = oct(int(v))[2:]
    elif i == "bksp":
        if len(v) == 1: # Replace single digit with 0
            new_value = "0"
        else: # Remove rightmost digit
            new_value = v[:-1]
    return new_value
  
space = set()
total = 0

for b in buttons: # Lazy
    space.add(int(evaluator(b, "0")))

for b in buttons: # Just stay in bed
    for bb in buttons:
        space.add(int(evaluator(b, evaluator(bb, "0"))))
        
for b in buttons: # Laaaaaaaaaaaaaaaazy
    for bb in buttons: # Just 
        for bbb in buttons: # stay in bed
            space.add(int(evaluator(b, evaluator(bb, evaluator(bbb, "0")))))

for i in space: # Don't want no money
    total += i # Don't want no bread

print(total)
