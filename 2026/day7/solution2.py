from collections import deque

import numpy as np

with open("input.txt") as f:
    data = f.read().strip().splitlines()

locations = {}
relative_lines = []
for line in data:
    if "is at" in line:
        k = line.split(" ")[0]
        v = tuple(map(int, line.split(" ")[-1].split(",")))
        locations[k] = v
    else:
        relative_lines.append(line)

# --- propagation: unchanged from your version ---
repetitions = 0
d = deque(relative_lines)
old_len = len(d)
while d and ('X' not in locations):
    fline = d.popleft()
    dst = fline.split(" ")[0]
    src = fline.split(" ")[-1]
    shift = fline.split(" ")[2]
    if src not in locations and shift != 'between':
        if dst not in locations:
            d.append(fline)
        else:
            dist = tuple(map(int, shift.split(",")))
            locations[src] = tuple(a - b for a, b in zip(locations[dst], dist))
    elif shift != 'between':
        dist = tuple(map(int, shift.split(",")))
        locations[dst] = tuple(a + b for a, b in zip(locations[src], dist))
    else:
        src1 = fline.split(" ")[-1]
        src2 = fline.split(" ")[-3]
        if src1 in locations and src2 in locations:
            locations[dst] = tuple((a + b) // 2 for a, b in zip(locations[src1], locations[src2]))
        elif src1 not in locations and src2 not in locations:
            d.append(fline)
        elif src1 not in locations and dst in locations:
            locations[src1] = tuple(2 * a - b for a, b in zip(locations[dst], locations[src2]))
        elif src2 not in locations and dst in locations:
            locations[src2] = tuple(2 * a - b for a, b in zip(locations[dst], locations[src1]))
        else:
            d.append(fline)

    if len(d) == old_len:
        repetitions += 1
    else:
        repetitions = 0
    old_len = len(d)
    if repetitions > len(d):          # a full lap of the queue with no progress
        break

if 'X' in locations:
    print("X (from propagation):", locations['X'])
    raise SystemExit

# --- linear system over the lines that are left ---
lines = list(d)


def terms_of(fline):
    """Return [(name, coefficient), ...] and the right-hand side (x, y) of one line."""
    w = fline.split(" ")
    if w[2] == "between":                       # Z is between P and Q  ->  2Z - P - Q = 0
        return [(w[0], 2), (w[3], -1), (w[5], -1)], np.zeros(2)
    dx, dy = map(int, w[2].split(","))          # Y is dx,dy from Z     ->  Y - Z = (dx, dy)
    return [(w[0], 1), (w[4], -1)], np.array([dx, dy], dtype=float)


unknown = sorted({n for fl in lines for n, _ in terms_of(fl)[0] if n not in locations})
col = {name: j for j, name in enumerate(unknown)}

A = np.zeros((len(lines), len(unknown)))
b = np.zeros((len(lines), 2))                   # column 0 = x, column 1 = y
for r, fl in enumerate(lines):
    terms, rhs = terms_of(fl)
    for name, coef in terms:
        if name in col:
            A[r, col[name]] += coef
        else:                                   # anchor: known point moves to the right side
            rhs = rhs - coef * np.array(locations[name], dtype=float)
    b[r] = rhs

print(f"{len(lines)} equations, {len(unknown)} unknowns")

sol, *_ = np.linalg.lstsq(A, b, rcond=None)     # solves x and y in one go

# is X pinned down? adding the row "1 at X" must not raise the rank
jx = col['X']
e = np.zeros(len(unknown))
e[jx] = 1
rank_a = np.linalg.matrix_rank(A)
rank_ae = np.linalg.matrix_rank(np.vstack([A, e]))
print("rank A:", rank_a, "| with X row:", rank_ae, "| X determined:", rank_a == rank_ae)

# the system itself must be consistent (residual ~ 0)
print("max residual:", np.abs(A @ sol - b).max())

x_raw = sol[jx]
print("X raw:", x_raw)
print("X:", tuple(int(round(v)) for v in x_raw))