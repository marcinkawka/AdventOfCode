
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

cost = {}
cost['r'] = 1
cost['v'] = 2
cost['b'] = 3
cost['g'] = 4
cost['y'] = 5
cost['o'] = 6
new_program = sorted(program[0], key=lambda x: cost[x])

program = "".join(new_program)

# program=['rybryb'] # rrbbyy - 32
# program=['vrvbvg'] # rvvvbg - 31
# program=['groovyyoyo'] # groovyyoyo - 55
# program=['roygbvroygbvroygbv'] # 103



print(program)

sum=0
old_location=0
current = root
shift=0

for step in program:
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