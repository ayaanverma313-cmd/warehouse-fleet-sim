from collections import deque


class Robot:
    def __init__(self, name, pos):
        self.name = name
        self.pos = pos
        self.carrying = False
        self.path = deque()

    def set_path(self, path):
        if path is not None:
            self.path = deque(path[1:])

    def move(self, robots):
        if len(self.path) == 0:
            return False

        next_pos = self.path[0]
        for other in robots:
            if other is not self and other.pos == next_pos:
                print(f"Robot {self.name} waiting at {self.pos} (blocked by Robot {other.name})")
                return False

        self.pos = self.path.popleft()
        return True

    def pick_up(self):
        self.carrying = True
        print(f"{self.name} picked up a package at {self.pos}")


def print_grid(grid, robots):
    for i in range(len(grid)):
        for j in range(len(grid[0])):
            symbol = grid[i][j]
            for robot in robots:
                if (i, j) == robot.pos:
                    symbol = robot.name
                    break
            print(symbol, end=" ")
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


floor = [
    [".", ".", ".", ".", "."],
    ["#", "#", ".", "#", "#"],
    ["#", ".", ".", ".", "."],
    [".", ".", ".", ".", "#"],
    [".", ".", "#", "#", "#"],
]

r1 = Robot("1", (0, 0))
r2 = Robot("2", (2, 4))
r1.set_path(bfs(floor, r1.pos, (3, 1)))
r2.set_path(bfs(floor, r2.pos, (0, 3)))
robots = [r1, r2]

tick = 0
max_ticks = 20
print(f"Tick {tick}")
print_grid(floor, robots)

while any(len(r.path) > 0 for r in robots) and tick < max_ticks:
    tick += 1
    moved_any = False
    for robot in robots:
        if robot.move(robots):
            moved_any = True

    print(f"\n--- Tick {tick} ---")
    print_grid(floor, robots)

    if not moved_any:
        print("Deadlock detected! All remaining robots are blocked.")
        break

if any(len(r.path) > 0 for r in robots) and tick == max_ticks:
    print("Simulation timed out before all robots finished.")
