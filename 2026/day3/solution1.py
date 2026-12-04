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
    sq = np.zeros([i,i])
    sq[0,0] = 1
    sq[i-1,0] = 1
    sq[0,i-1] = 1
    sq[i-1,i-1] = 1

    #now we need to do convolution
    result = convolve2d(arr, sq, mode='same')
    squares+= np.sum(result==4)

print(squares)