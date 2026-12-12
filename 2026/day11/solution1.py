# 2026 -> 3545.

acc = 2026

with open('input.txt') as f:
    data = f.readlines()

def is_integer(s: str) -> bool:
    if s[:1] in ("+", "-"):
        s = s[1:]
    return s.isascii() and s.isdigit()

def run_calculation(l:str)->None:
    global acc
    if is_integer(l[2]):
        el1=int(l[2])
    else:
        el1=acc

    if is_integer(l[4]):
        el2=int(l[4])
    else:
        el2=acc
    op = l[3]
    if op =='+':
        print(f"acc = {el1} + {el2}")
        acc = el1 + el2
    else:
        print(f"acc = {el1} - {el2}")
        acc = el1 - el2
                
for line in data:
    l =line.strip().split(' ')
    if 'if' in l:
        cond_ind = l.index('if')+2
        cond = l[cond_ind]
        val = int(l[cond_ind+1])
        if cond == '<' and acc < val:
            run_calculation(l)            
        elif  cond == '>' and acc > val:
            run_calculation(l)
        else:
            pass #unsatisfied condition
    else:
        run_calculation(l)
    # print(line)
    # input(acc)
print(acc)