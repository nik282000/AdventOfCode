'''
For step n
    Grab a string of chars from position n to n + n
    Add them to the end of the string in reverse order

Step 1
    Grab 1 char at first posititon
    
Step 2
    Grab 2 chars starting at second position
    
    .
    .
    .

Until string is password start + password length long
'''
seed = 'abcde'
pw_start = 60
pw_length = 8



n = 1
while len(seed) < (pw_start + pw_length):
    grab = seed[n-1:(n-1 + n)]
    seed = seed + grab[::-1]
    print(n)
    n += 1

print(seed[pw_start - 1:pw_start - 1 + pw_length])
