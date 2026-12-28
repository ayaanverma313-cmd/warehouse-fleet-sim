def get_neighbors(grid, position):
    r, c = position
    neighbors = []
    # Up, Down, Left, Right
    directions = [(-1, 0), (1, 0), (0, -1), (0, 1)]
    for dr, dc in directions:
        nr = r + dr
        nc = c + dc
        # Skip positions outside the warehouse
        if not (0 <= nr < len(grid) and 0 <= nc < len(grid[0])):
            continue
        # Skip walls
        if grid[nr][nc] == "#":
            continue
        neighbors.append((nr, nc))
    return neighbors

#Warehouse Map
# "." represents an empty cell
# "#" represents a wall or shelf

floor = [
    [".", ".", ".", ".", "."],
    ["#", "#", ".", "#", "#"],
    ["#", ".", ".", ".", "."],
    [".", ".", ".", ".", "#"],
    [".", ".", "#", "#", "#"],
]
