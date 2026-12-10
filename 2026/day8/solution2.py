'''
--- Part Two ---
The pass facility warden says the pass password word does not pass. The Elves look worried for a moment, but then realize they forgot to tell you about a recent change to the security protocol:

You need to add 100000000000000 to the "Password start" value.

So, using the same example as before:

Seed: abcde
Password start: 60
Password length: 8
The actual password start value you would need to use in this example is 100000000000060. 
After running the string extension algorithm a bit longer, you can find the correct password 
in the extended string by looking at the 8 letters starting with the 100000000000060th letter: edebcaac.

Add 100000000000000 to your password start. What is the new password?
'''

with open('input.txt') as f:
    data = f.read().strip().splitlines()

seed = data[0].split(' ')[1]
start = int(data[1].split(' ')[2]) +100000000000000
length = int(data[2].split(' ')[2])

L0 = len(seed)
pos =0
subs_len=1
preliminary_iterations = 30
while preliminary_iterations >0:
    seed = seed + seed[pos:pos+subs_len][::-1]
    # print(seed)
    # print(' '*pos +'^'*subs_len)
    pos = pos + 1
    subs_len +=1
    preliminary_iterations-=1

import math

password=''

while len(password)<length:

    p=start-1+len(password)
    while p>=len(seed):
        m = p-L0
        d = int(1+8*m)
        n1 = (-1+math.isqrt(d))//2

        k = n1
        subs_start = L0+k*(k+1)//2
        j=p-subs_start
        p=2*k-j

    password+=seed[int(p)]

print(password)