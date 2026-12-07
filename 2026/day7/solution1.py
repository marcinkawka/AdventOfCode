
from collections import deque

with open("input.txt") as f:
    data = f.read().strip().splitlines()

locations = {}
relative_lines = []
# first the absolute locations
for line in data:
    if "is at" in line:
        k = line.split(" ")[0]
        v = tuple(map(int, line.split(" ")[-1].split(",")))
        locations[k] = v
    else:
        relative_lines.append(line)



d = deque(relative_lines)
while d and 'SHOVEL' not in locations:
    fline = d.popleft()
    dst = fline.split(" ")[0]
    src = fline.split(" ")[-1]
    shift = fline.split(" ")[2]
    if src not in locations:
        d.append(fline)
    elif shift !='between':
        dist = tuple(map(int, fline.split(" ")[2].split(",")))
        locations[dst] = tuple(a + b for a, b in zip(locations[src], dist))
    else: 
        src1 = fline.split(" ")[-1]
        src2 = fline.split(" ")[-3]
        if src1 not in locations or src2 not in locations:
            d.append(fline)
        else:
            locations[dst] = tuple((a + b) // 2 for a, b in zip(locations[src1], locations[src2]))

print(locations['SHOVEL'])