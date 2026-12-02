
world = 'roygbv'

with open("input.txt", "r") as f:
    program = f.read().strip().splitlines()

class Node:
    def __init__(self, value):
        self.value = value
        self.next = None


for i in range(len(world)):
    node = Node(world[i])
    if i == 0:
        root = node
    else:
        prev.next = node
    prev = node

node.next = root  # Make it circular

# rearagement costs:
rc = {}
for w1 in world:
    for w2 in world:
        if w1 == w2:
            rc[(w1, w2)] = 6
        else:
            # find the distance from w1 to w2 in the circular list
            current = root
            shift = 0
            while True:
                current = current.next
                shift += 1
                if current.value == w1:
                    break
            # now current is at w1, find distance to w2
            distance = 0
            while True:
                current = current.next
                distance += 1
                if current.value == w2:
                    break
            rc[(w1, w2)] = distance

program=['rybryb'] # rrbbyy - 32
# program=['vrvbvg'] # rvvvbg - 31
# program=['groovyyoyo'] # groovyyoyo - 55
# program=['roygbvroygbvroygbv'] # 103

new_program = []
for i in range(len(program[0])):
    w1 = program[0][i]
    print(f"step: {i}, current program: {program[0][i]}")
    
    rc[(w1, w2)]

sum=0
old_location=0
current = root
shift=0

for step in program[0]:
    # I miss do{} while loops in python, so I will use a while True loop with a break statement
    while True: 
        current = current.next
        shift +=1
        if current.value == step:
            break
        

    sum+=shift
    print(f"step: {step}, shift: {shift}, current_sum: {sum}")
    shift=0

print(sum)  