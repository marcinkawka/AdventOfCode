with open('input.txt') as f:
    data = f.read().strip().splitlines()

seed = data[0].split(' ')[1]
start = int(data[1].split(' ')[2])
length = int(data[2].split(' ')[2])

subs_len=1
pos=0
while True:
    seed = seed + seed[pos:pos+subs_len][::-1]
    print(seed)
    print(' '*pos +'^'*subs_len)
    pos = pos + 1
    subs_len +=1
    if(len(seed) >start+length):
        break

print(f"Password {seed[start-1:start-1+length]}")
