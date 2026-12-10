
with open('input1.txt') as f:
    data = f.read().strip().splitlines()

print(data)

import numpy as np
arr = np.array([list(w) for w in data])
arr[3, 3]
(arr == '#').sum()


arr[0,0] ='F'
arr[-1,0] ='L'
arr[0,-1] ='7'
arr[-1,-1] ='J'

solution =[]

def stawiaj(loc:tuple, val:str):
    if arr[loc]=='.':
        solution.append(r)
        arr[loc]=val
    
# def stawiaj(r):
#         if r == n:
#             rozwiazania.append(uklad[:])
#             return
#         for c in range(n):
#             if c in kol or (r - c) in skos1 or (r + c) in skos2:
#                 continue
#             kol.add(c); skos1.add(r - c); skos2.add(r + c)
#             uklad.append(c)
#             stawiaj(r + 1)
#             uklad.pop()
#             kol.remove(c); skos1.remove(r - c); skos2.remove(r + c)

#     stawiaj(0)
#     return rozwiazania