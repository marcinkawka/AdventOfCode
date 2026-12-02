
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

# program=['roygbv']
# program=['obbvb']
# program=['vvvvvv']
# obbvb - 16 :1,3,6,1,5
# A robot with program roygbv would travel a total distance of 11.
# A robot with program vbgyor would travel a total distance of 30.
# A robot with program vvvvvv would travel a total distance of 35.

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