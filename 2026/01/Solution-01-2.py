puzzle = open('input', 'r')
#puzzle = open('example', 'r')
raw_input = puzzle.readlines()
puzzle.close

id_list = []
unique_list = set()
counts = []

for l in raw_input:
    id_list.append(int(l.strip()))
    unique_list.add(int(l.strip()))

for id in unique_list:
    counts.append([id_list.count(id), id])
    
counts.sort(reverse=True)
answer = counts[-1][1] * counts[-2][1] * counts[-3][1]

print(answer)
