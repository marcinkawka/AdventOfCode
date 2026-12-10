
with open("input0.txt", "r") as f:
    lines = f.readlines()





for line in lines:
    seq=[]
    p1=0
    p2=0
    line = line.strip()
    alphabet = set(line)
    alphabet.discard('?')    
    print(f"\nLine: {line} Alphabet: {alphabet}")
    for c in line:
        if c not in seq:
            seq.append(c)
            p1+=1        
        else:
            if seq[p2] != c:
                print(f"Mismatch: {seq[p2]} != {c} at position {p2}")
                break
            else:
                p2+=1
                if p2 == len(seq):
                    p2=0
    seq = "".join(seq)
    while seq.startswith('?'):
        seq = seq[1:]
    while seq.endswith('?'):
        seq = seq[:-1]
    print(f"Unique characters: {seq} Count: {len(seq)}")