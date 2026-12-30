from engine.state import Robot
from planners.bfs_astar import bfs


def generate_robots(grid, count, rng):
    cells = []

    for r in range(len(grid)):
        for c in range(len(grid[0])):
            if grid[r][c] == ".":
                cells.append((r, c))

    if count < 0 or count > len(cells):
        raise ValueError("Invalid number of robots")

    positions = rng.sample(cells, count)
    robots = []

    for i in range(count):
        robot = Robot(str(i + 1), positions[i])
        robots.append(robot)

    return robots


def generate_goals(robots, cells, rng, grid):
    used_goals = set()
    goals = []

    for robot in robots:
        possible_goals = []

        for cell in cells:
            if cell != robot.pos and cell not in used_goals:
                path = bfs(grid, robot.pos, cell)

                if path is not None:
                    possible_goals.append(cell)

        if not possible_goals:
            raise ValueError("No available destination for robot")

        goal = rng.choice(possible_goals)

        used_goals.add(goal)
        goals.append(goal)

    return goals