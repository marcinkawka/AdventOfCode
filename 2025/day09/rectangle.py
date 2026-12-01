import csv
import numpy as np
from scipy.spatial.distance import pdist, squareform

def print_matrix(X, rectangle=None):
    max_x = np.max(X[:, 0])+1
    max_y = np.max(X[:, 1])+2
    matrix = np.zeros((max_x + 1, max_y + 1), dtype=int)
    for coord in X:
        matrix[coord[0], coord[1]] = 1
    
    if rectangle:
        (x1, y1), (x2, y2) = rectangle
        x_min, x_max = min(x1, x2), max(x1, x2)
        y_min, y_max = min(y1, y2), max(y1, y2)
        for i in range(x_min, x_max + 1):
            for j in range(y_min, y_max + 1):
                matrix[i, j] = 2  # Mark rectangle area with a different value
    print(matrix)

array = []
with open('input.txt', mode='r') as csvfile:
    reader = csv.reader(csvfile)
    for row in reader:
        array.append(row)

X = np.array(array, dtype=int)

distance_matrix = squareform(pdist(X, metric='cityblock'))

max_distance = np.max(distance_matrix)
max_indices = np.where(distance_matrix == max_distance)
point1_idx, point2_idx = max_indices[0][0], max_indices[1][0]

print_matrix(X)
print(f"Maximum distance: {max_distance}")
print_matrix(X, rectangle=(X[point1_idx], X[point2_idx]))

print(f"Between points {point1_idx} and {point2_idx}")
print(f"Point 1: {X[point1_idx]}")
print(f"Point 2: {X[point2_idx]}")
rectangle_area = (np.abs(X[point1_idx][0] - X[point2_idx][0])+1) * (np.abs(X[point1_idx][1] - X[point2_idx][1])+1)
print(f"Rectangle area formed by these points: {rectangle_area}")

