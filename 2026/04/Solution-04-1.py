puzzle = open('input', 'r')
raw_input = puzzle.readlines()
puzzle.close

codes = []

for l in raw_input:
    codes.append(l.strip())

'''
Find the smallest sub-string lenght that fits a given string, trainling chars are ignored

String      Sub-string  Lenght
rgbrgbrgbr  <- rgb      3
rgb

?rv         <- vr       2
vr

o??v???y    <- ovyvo    5
ovyvo
o.yv.

??bg?v??    <- bvbg     4
bvbg

??b?????    <- b        1
b

???         <- r        1
r
'''

'''
Sweep over the string s with candidate c
If s[i] == c[i%len(c)] or c[i%len(c)] == ? call it a match keep checking chars
If c[i%len(c)] == ? sub in s[i] then start over at i=0, check new candidate string!
Else s[i] != c[i%len(c)] bail out!
'''

def checker(s, c): # Forgive me
    i = 0
    while i < len(s):
        if s[i] == "?" or s[i] == c[i%len(c)]:
            pass
        elif c[i%len(c)] == "?":
            c = list(c)
            c[i%len(c)] = s[i]
            c = ''.join(c)
            i = 0
        else:
            return False
        i += 1
    return True

total = 0

for j in codes:
    code = j
    for i in range(len(j)):
        if checker(code,code[0:i+1]):
            total += i + 1
            break

print(total)
