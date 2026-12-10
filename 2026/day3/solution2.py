import numpy as np
from scipy.signal import convolve2d

lines = []

with open("input.txt", "r") as f:
    content = f.read()
    lines = content.split("\n")

lines2 = [[1 if char == "#" else 0 for char in line] for line in lines[:-1]]  # Exclude the last empty line

arr = np.array(lines2)
squares = 0
for i in range(1, arr.shape[0]+1):
    #generate "squares" with corners of 1s and the rest 0s (a mask for convolution)
    for j in range(i-1): #keep j=0 for part1 / loop for part2
        sq = np.zeros([i,i])
        sq[0,j] = 1
        sq[j,-1] = 1

        sq[i-1-j,0] = 1
        sq[i-1,i-1-j] = 1
        
        result = convolve2d(arr, sq, mode='same')
        sqq = np.sum(result==4)
        print(f"shape {i} mask {j} squares found: {sqq}")
        # print(sq)
        squares+= sqq

print(f"Total squares found: {squares}")