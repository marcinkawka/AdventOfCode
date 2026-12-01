
from collections import Counter

c = Counter()

with open('input.txt', 'r') as f:
    while True:
        data = f.readline().strip()
        if not data:
            break
        c[data] += 1

res =1
for n in c.most_common(3):
    res *= int(n[0])
print('Most common values multiplied:', res)

res =1
for n in c.most_common()[:-4:-1]:
    res *= int(n[0])

print('Least common values multiplied:', res)