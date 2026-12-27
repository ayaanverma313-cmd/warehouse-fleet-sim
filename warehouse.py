from collections import deque
import heapq


class Robot:
    def __init__(self, name, pos):
        self.name = name
        self.pos = pos
        self.carrying = False
        self.path = deque()

    def set_path(self, path):
        if path is not None:
            # Skip index 0 because the robot is already at its starting cell.
            self.path = deque(path[1:])

    def move(self, robots):
        if len(self.path) == 0:
            return False

        next_pos = self.path[0]
        for other in robots:
            if other is not self and other.pos == next_pos:
                print(f"Robot {self.name} blocked by Robot {other.name}")
                return False

        self.pos = self.path.popleft()
        return True

    def pick_up(self):
        self.carrying = True
        print(f"Robot {self.name} picked up a package")


def get_neighbors(grid, position):
    r, c = position
    neighbors = []

    for dr, dc in [(-1, 0), (1, 0), (0, -1), (0, 1)]:
        nr, nc = r + dr, c + dc
        if not (0 <= nr < len(grid) and 0 <= nc < len(grid[0])):
            continue
        if grid[nr][nc] == "#":
            continue
        neighbors.append((nr, nc))

    return neighbors


def manhattan(a, b):
    return abs(a[0] - b[0]) + abs(a[1] - b[1])


def reconstruct_path(came_from, goal):
    if goal not in came_from:
        return None

    path = []
    cell = goal
    while cell is not None:
        path.append(cell)
        cell = came_from[cell]

    return path[::-1]


def print_grid(grid, robots):
    for i in range(len(grid)):
        for j in range(len(grid[0])):
            symbol = grid[i][j]
            for robot in robots:
                if robot.pos == (i, j):
                    symbol = robot.name
                    break
            print(symbol, end=" ")
        print()


def bfs(grid, start, goal):
    q = deque([start])
    came_from = {start: None}

    while q:
        current = q.popleft()
        if current == goal:
            break

        for neighbor in get_neighbors(grid, current):
            if neighbor in came_from:
                continue
            came_from[neighbor] = current
            q.append(neighbor)

    return reconstruct_path(came_from, goal)


def astar(grid, start, goal):
    pq = []
    heapq.heappush(pq, (manhattan(start, goal), start))
    came_from = {start: None}
    g_score = {start: 0}

    while pq:
        f, current = heapq.heappop(pq)
        if current == goal:
            break

        for neighbor in get_neighbors(grid, current):
            new_g = g_score[current] + 1
            if neighbor not in g_score or new_g < g_score[neighbor]:
                g_score[neighbor] = new_g
                came_from[neighbor] = current
                new_f = new_g + manhattan(neighbor, goal)
                heapq.heappush(pq, (new_f, neighbor))

    return reconstruct_path(came_from, goal)


def reserve_path(robot, reserved, parked):
    r, c = robot.pos
    reserved[(r, c, 0)] = robot.name

    t = 0
    for position in robot.path:
        t += 1
        r, c = position
        reserved[(r, c, t)] = robot.name

    # Robot stays parked at its final cell for all ticks >= t.
    parked[(r, c)] = (t, robot.name)


floor = [
    [".", ".", ".", ".", "."],
    ["#", "#", ".", "#", "#"],
    ["#", ".", ".", ".", "."],
    [".", ".", ".", ".", "#"],
    [".", ".", "#", "#", "#"],
]

start = (0, 0)
goal = (3, 1)

print("BFS Path:", bfs(floor, start, goal))
print("A* Path:", astar(floor, start, goal))

# reserved: (row, col, tick) -> robot name
# parked:   (row, col) -> (arrival_tick, robot name)
reserved = {}
parked = {}

r1 = Robot("1", (0, 0))
r2 = Robot("2", (2, 4))
robots = [r1, r2]

goal1 = (3, 1)
goal2 = (0, 3)

path1 = astar(floor, r1.pos, goal1)
if path1 is None:
    raise ValueError("Robot 1 cannot reach its destination")
r1.set_path(path1)
reserve_path(r1, reserved, parked)

print("\nReserved:", reserved)
print("Parked:", parked)

path2 = astar(floor, r2.pos, goal2)
if path2 is None:
    raise ValueError("Robot 2 cannot reach its destination")
r2.set_path(path2)

tick = 0
max_ticks = 20

print(f"\n--- Tick {tick} ---")
print_grid(floor, robots)

while any(len(robot.path) > 0 for robot in robots):
    if tick >= max_ticks:
        print("Simulation timed out!")
        break

    tick += 1
    moved_any = False

    for robot in robots:
        if robot.move(robots):
            moved_any = True

    print(f"\n--- Tick {tick} ---")
    print_grid(floor, robots)

    if not moved_any:
        print("Stall detected! No robot moved.")
        break

if all(len(robot.path) == 0 for robot in robots):
    print("\nAll robots reached their destinations!")
