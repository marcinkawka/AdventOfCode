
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


repetitions = 0
d = deque(relative_lines)
old_len = len(d)
while d and ( 'X' not in locations):
    fline = d.popleft()
    dst = fline.split(" ")[0]
    src = fline.split(" ")[-1]
    shift = fline.split(" ")[2]
    if src not in locations and shift !='between': 
        if dst not in locations:
            d.append(fline) # two unknowns, put it back in the queue

        elif shift !='between': # src is unknown, but dst is known, we can calculate src
            dist = tuple(map(int, fline.split(" ")[2].split(",")))
            locations[src] = tuple(a - b for a, b in zip(locations[dst], dist))

    elif shift !='between': # dst is unknown, but src is known, we can calculate dst
        dist = tuple(map(int, fline.split(" ")[2].split(",")))
        locations[dst] = tuple(a + b for a, b in zip(locations[src], dist))
    else:   
        src1 = fline.split(" ")[-1] #BHWW is between JGCWPD and TTCJJH
        src2 = fline.split(" ")[-3]
        if src1 in locations and src2 in locations:
            locations[dst] = tuple((a + b) // 2 for a, b in zip(locations[src1], locations[src2]))
        elif src1 not in locations and src2 not in locations:
            d.append(fline) # both sources are unknown, put it back in the queue
        elif src1 not in locations and dst in locations: # src1 is unknown, but src2 is known, we can calculate src1
            locations[src1] = tuple(2 * a - b for a, b in zip(locations[dst], locations[src2]))
        elif src2 not in locations and dst in locations: # src2 is unknown, but src1 is known, we can calculate src2
            locations[src2] = tuple(2 * a - b for a, b in zip(locations[dst], locations[src1]))
        else:
            d.append(fline) # one source is unknown, but dst is unknown too, put it back in the queue

    if len(d) == old_len:
        repetitions +=1
    else:
        repetitions = 0
    old_len = len(d)

    if repetitions > 1000:
        print("Too many repetitions, breaking out of the loop")
        break

edges = dict()
backup_d = d

while d:
    #building graph
    fline = d.popleft()
    dst = fline.split(" ")[0]
    src = fline.split(" ")[-1]
    shift = fline.split(" ")[2]
    if shift !='between': 
        if src not in edges:
            edges[src] = []
        edges[src].append(dst)
        if dst not in edges:
            edges[dst] = []
        edges[dst].append(src)
    else:
        src1 = fline.split(" ")[-1] #BHWW is between JGCWPD and TTCJJH
        src2 = fline.split(" ")[-3]
        if src1 not in edges:
            edges[src1] = []
        edges[src1].append(dst)
        if src2 not in edges:
            edges[src2] = []
        edges[src2].append(dst)
        if dst not in edges:
            edges[dst] = []
        edges[dst].append(src1)
        edges[dst].append(src2)

search=deque(['X'])
min_graph=dict()

import pprint as pp 

while len(search)>0:
    s = search.popleft()
    if s in edges:
        min_graph[s]=edges[s]
    for e in edges[s]:
        if e not in min_graph:
            search.append(e)

pp.pprint(min_graph)    

for key in min_graph:
    if key in locations:
        print(locations[key])