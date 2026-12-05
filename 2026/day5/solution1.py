import numpy as np
from itertools import product

with open('input.txt', 'r') as file:
    lines = file.readlines()

def act(state,button)->int:
    button = button[1:-1]
    if button == 'oct':
        state = int(str(oct(state)[2:]))
    elif button == 'bksp':
        state = int(str(state)[:-1]) if len(str(state))>1 else 0
    elif '->' in button:
        A,B = button.split('->')
        state = int(str(state).replace(A,B))
    elif button.startswith('/'):
        state = state//int(button[1:])
    elif button.startswith('*'):
        state = state*int(button[1:])
    else:
        state = 10*state+int(button)
    return state

res={}

keys = lines[0].split(' ')
print(keys)

for r in range(1,4):
    for p in product(keys,repeat=r):
        state = 0
        # print(p)
        for button in p:
            state = act(state,button)

        res[state] = p
    
total=0
for k,v in sorted(res.items(), key=lambda x: x[0], reverse=False):
    print(k,v)
    total += k

print('Total:',total)