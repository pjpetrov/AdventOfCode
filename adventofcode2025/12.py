input = '''0:
###
##.
##.

1:
###
##.
.##

2:
.##
###
##.

3:
##.
###
##.

4:
###
#..
###

5:
###
.#.
###

4x4: 0 0 0 0 2 0
12x5: 1 0 1 0 2 2
12x5: 1 0 1 0 3 2'''

figures = {}

for paragraph in input.split('\n\n'):
    lines = paragraph.splitlines()
    id = lines[0]
    if 'x' in id:
        parse_frame(line)
        continue
    
    id = id[:-1]
    anchor = lines[1:]
    for y in range(len(anchor)):
        line = anchor[y]
        for x in range(len(line)):
            ch = line[x]
            if ch == "#":
                figures.setdefault(id, []).append((y,x))
                
print(figures)




 
