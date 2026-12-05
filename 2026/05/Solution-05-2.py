import sys

sys.setrecursionlimit(5000) # Yeah, such a smart thing to do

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

Try EVERY combo of button presses to get every possible 4 digit number (<10000)

Recussion, MF! Do you speak it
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

def big_search(v): # Start searching at v (string)
    for b in buttons: # Check all button presses
        result = evaluator(b, v)
        if (int(result) not in space) and int(result) < 10000: # If result is new AND 4 digits
            space.add(int(result)) # Add the result to the set space
            big_search(result) # And keep searching from that value

space = set()
space.add(0)
total = 0

big_search("0")

for i in space:
    total += i

print(total)
