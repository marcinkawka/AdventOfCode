
from pulp import LpProblem, LpVariable, LpMinimize, lpSum, LpStatus, value
import numpy as np

packages =[]
spaces = []
package_id = None
with open('input.txt') as f:
    while True:
        line = f.readline()
        if not line:
            break
        if ':' not in line and '#' in line:
            package.append(list(line.strip()))
        elif ':' in line and 'x' not in line:
            name, rest = line.split(':')
            if package_id is not None:
                pack = np.array([[1 if c == '#' else 0 for c in row] for row in package])
                packages.append({package_id: pack})
            package_id = int(name.strip().split(':')[0])
            package = []
        elif 'x' in line:
            if package_id is not None:
                pack = np.array([[1 if c == '#' else 0 for c in row] for row in package])
                packages.append({package_id: pack})
                package_id = None
            size, requirements = line.split(':')
            width, height = map(int, size.strip().split('x'))
            spaces.append({'size': (width, height), 'requirements': np.array(requirements.strip().split(' '), dtype=int)})
        else:
            pass

n_pack_types= len(packages)

for space in spaces[:1]:
    print(space)
    total_required = np.sum(space['requirements'])
    required_per_type = space['requirements']
    width, height = space['size']

    # Create a list of all items to be placed, expanding the requirements
    items_to_place = []
    for p_idx, count in enumerate(required_per_type):
        for _ in range(count):
            items_to_place.append(p_idx)
    
    n_items = len(items_to_place)
    
    # Variables for the top-left coordinate of each item
    x = LpVariable.dicts("x", range(n_items), 0, width, cat="Integer")
    y = LpVariable.dicts("y", range(n_items), 0, height, cat="Integer")

    model = LpProblem("Packing", LpMinimize)
    # Variables indicating if an item is placed (1 if placed, 0 otherwise)
    # In this specific formulation, we are assuming all items in items_to_place MUST be placed
    # to satisfy the exact count requirement.
    # However, usually packing problems involve selecting WHICH items to place or ensuring non-overlap.
    # Based on the prompt "create a constraint that there must be exactly required_per_type[i] packages placed",
    # and the fact that `items_to_place` was constructed by expanding `required_per_type`,
    # the existence of the variables x[i] and y[i] for i in range(n_items) implicitly handles the count
    # if we enforce that they are valid placements.
    
    # If the intention is to select from a larger pool, we would need a binary variable `placed[i]`.
    # But here, `items_to_place` is exactly the list of items required.
    # So, we just need binary variables to represent the placement orientation (if rotation is allowed)
    # or just the fact that they exist within the bounds.
    
    # Let's assume we need a binary variable to indicate if item i is actually used, 
    # although the loop construction suggests we are trying to fit exactly these items.
    # If the problem is "fit all these items into the box", then the constraint is simply that
    # all `n_items` are placed validly.
    
    # However, often in these problems, we might have a "placed" variable.
    # Let's define a binary variable for each item indicating if it is placed.
    placed = LpVariable.dicts("placed", range(n_items), 0, 1, cat="Binary")

    # Constraint: Exactly required_per_type[p_idx] packages of type p_idx must be placed.
    # Since items_to_place is already constructed to have exactly the right number of items
    # for each type (it's the expanded list), we just need to ensure that for every item `i` 
    # in `items_to_place`, `placed[i] == 1`.
    
    # Group items by their original package type index to sum them up
    for type_idx in range(n_pack_types):
        # Get indices in items_to_place that correspond to this package type
        current_type_indices = [i for i, p_id in enumerate(items_to_place) if p_id == type_idx]
        
        # The sum of placed variables for this type must equal the requirement
        # Note: Since items_to_place was built *from* required_per_type, len(current_type_indices)
        # is already equal to required_per_type[type_idx].
        # So this constraint effectively forces all items in the list to be placed.
        if current_type_indices:
                model += lpSum([placed[i] for i in current_type_indices]) == required_per_type[type_idx]
        # Add constraints for non-overlapping and boundary conditions
        # This is a complex part. Standard MILP for 2D packing usually involves:
        # 1. Boundary constraints: x[i] + width[i] <= W, y[i] + height[i] <= H
        # 2. Non-overlap constraints: For every pair (i, j), one of the following must be true:
        #    - i is to the left of j (x[i] + w[i] <= x[j])
        #    - i is to the right of j (x[j] + w[j] <= x[i])
        #    - i is above j (y[i] + h[i] <= y[j])
        #    - i is below j (y[j] + h[j] <= y[i])
        
        # Since packages are irregular shapes (numpy arrays of 0s and 1s), this is much harder.
        # A common simplification for irregular shapes in grid-based packing is to discretize the grid.
        # Let's assume we are placing them on a grid.
        
        # Variables: grid[x][y][i] is binary, 1 if item i covers cell (x, y)
        # This can be very large.
        
        # Alternative approach given the context of Advent of Code or similar puzzles:
        # The shapes are defined by 0/1 matrices.
        # Let's define binary variables pos[i][u][v] = 1 if item i is placed with its top-left corner at (u, v).
        
        # Create binary variables for each possible position of each item
        # pos[i][u][v] == 1 means item i is placed at coordinate (u, v)
        pos = {}
        for i in range(n_items):
            p_idx = items_to_place[i]
            # Get the shape matrix for this package type
            # packages is a list of dicts like [{id: array}, ...]. We need to find the array.
            # The structure of `packages` seems to be a list of single-key dictionaries based on parsing logic.
            # Let's extract the array.
            pack_shape = list(packages[p_idx].values())[0]
            p_h, p_w = pack_shape.shape
            
            for u in range(width - p_w + 1):
                for v in range(height - p_h + 1):
                    pos[(i, u, v)] = LpVariable(f"pos_{i}_{u}_{v}", 0, 1, cat="Binary")

        # Constraint 1: Each item must be placed exactly once (if placed[i] is 1)
        # Or simply exactly once if we assume all must fit.
        for i in range(n_items):
            model += lpSum([pos[(i, u, v)] for u in range(width) for v in range(height) if (i, u, v) in pos]) == 1

        # Constraint 2: No two items can overlap on any grid cell
        # For each cell (x, y) in the container space:
        # Sum of (pos[i][u][v] * shape[x-u][y-v]) for all i, u, v must be <= 1
        
        for x_cell in range(width):
            for y_cell in range(height):
                cell_coverage = []
                for i in range(n_items):
                    p_idx = items_to_place[i]
                    pack_shape = list(packages[p_idx].values())[0]
                    p_h, p_w = pack_shape.shape
                    
                    # Check all possible top-left positions (u, v) for item i
                    # that would cause it to cover (x_cell, y_cell)
                    # Item covers (x, y) if u <= x < u + p_w AND v <= y < v + p_h
                    # AND pack_shape[y-v][x-u] == 1 (assuming shape is [row][col] -> [y][x])
                    
                    # Range of u: x_cell - p_w + 1 to x_cell
                    start_u = max(0, x_cell - p_w + 1)
                    end_u = min(width - p_w, x_cell)
                    
                    # Range of v: y_cell - p_h + 1 to y_cell
                    start_v = max(0, y_cell - p_h + 1)
                    end_v = min(height - p_h, y_cell)
                    
                    for u in range(start_u, end_u + 1):
                        for v in range(start_v, end_v + 1):
                            # Check if the specific cell in the package shape is solid
                            # shape is (rows, cols) -> (y, x)
                            if pack_shape[y_cell - v, x_cell - u] == 1:
                                if (i, u, v) in pos:
                                    cell_coverage.append(pos[(i, u, v)])
                
                if cell_coverage:
                    model += lpSum(cell_coverage) <= 1

    # Solve the model
    # Note: This assumes 'model' was initialized earlier (e.g. model = LpProblem("Packing", LpMinimize))
    model.solve()
    print("Status:", LpStatus[model.status])

    if model.status == 1:
        final_grid = np.full((height, width), '.', dtype=str)
        for i in range(n_items):
            p_idx = items_to_place[i]
            pkg_dict = packages[p_idx]
            pkg_id = list(pkg_dict.keys())[0]
            pkg_arr = list(pkg_dict.values())[0]
            h_p, w_p = pkg_arr.shape
            
            for u in range(width):
                for v in range(height):
                    if (i, u, v) in pos and value(pos[(i, u, v)]) > 0.5:
                        for r in range(h_p):
                            for c in range(w_p):
                                if pkg_arr[r, c] == 1:
                                    final_grid[v + r, u + c] = str(pkg_id)[-1]

        for row in final_grid:
            print("".join(row))