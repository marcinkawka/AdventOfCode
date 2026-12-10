
with open('input1.txt') as f:
    data = f.read().strip().splitlines()

import numpy as np
arr = np.array([list(w) for w in data])

#numbers for robots
for i, loc in enumerate(np.argwhere(arr=='@')):
    arr[tuple(loc.T)]=i

goals = np.argwhere(arr=='S')

robot_id=0
track = []
score=0
visited=set()
while True:
    #calculate h()+f(sąsiedzi)
    # wybierz best sąsiada i powtarzaj
    # licz manhatan distance