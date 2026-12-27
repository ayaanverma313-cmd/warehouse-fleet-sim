from collections import deque


def print_grid(grid):
    for i in range(len(grid)):
        for j in range(len(grid[0])):
            print(grid[i][j], end=" ")
        print()


def bfs(grid, start, goal):
    q = deque([start])
    came_from = {start: None}

    while q:
        r, c = q.popleft()
        if (r, c) == goal:
            break
        for dr, dc in [(-1, 0), (1, 0), (0, -1), (0, 1)]:
            nr, nc = r + dr, c + dc
            if (
                0 <= nr < len(grid)
                and 0 <= nc < len(grid[0])
                and grid[nr][nc] != "#"
                and (nr, nc) not in came_from
            ):
                came_from[(nr, nc)] = (r, c)
                q.append((nr, nc))

    if goal not in came_from:
        return None

    path = []
    cell = goal
    while cell is not None:
        path.append(cell)
        cell = came_from[cell]
    return path[::-1]


def move_animation(path, grid):
    if path is None:
        print("No Path Found")
        return
    print_grid(grid)
    for t in range(len(path) - 1):
        print()
        print("------------------------------")
        print()
        grid[path[t][0]][path[t][1]] = "."
        grid[path[t + 1][0]][path[t + 1][1]] = "R"
        print_grid(grid)


floor = [
    [".", "R", ".", ".", "."],
    ["#", "#", ".", "#", "#"],
    ["#", ".", ".", ".", "D"],
    [".", "P", ".", ".", "#"],
    [".", ".", "#", "#", "#"],
]

path1 = bfs(floor, (0, 1), (3, 1))
if path1 is None:
    print("No path to package!")
else:
    move_animation(path1, floor)
    path2 = bfs(floor, (3, 1), (2, 4))
    if path2 is None:
        print("No path to drop-off!")
    else:
        move_animation(path2, floor)
