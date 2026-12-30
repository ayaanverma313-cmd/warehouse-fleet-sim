import random

from engine.grid import floor
from engine.scenarios import generate_goals, generate_robots
from engine.simulator import Simulator, reserve_path
from planners.bfs_astar import space_time_astar


def run_simulation(seed, count):
    grid = floor
    cells = []

    for r in range(len(grid)):
        for c in range(len(grid[0])):
            if grid[r][c] == ".":
                cells.append((r, c))

    rng = random.Random(seed)

    robots = generate_robots(grid, count, rng)
    goals = generate_goals(robots, cells, rng, grid)

    reserved = {}
    parked = {}
    max_time = 50

    for robot, goal in zip(robots, goals):
        path = space_time_astar(
            grid, robot.pos, goal, reserved, parked, max_time
        )

        assert path is not None, f"No path for Robot {robot.name}"

        robot.set_path(path)
        reserve_path(robot, reserved, parked)

    sim = Simulator(grid, robots)

    history = []

    for _ in range(5):
        sim.step()

        positions = []

        for robot in sim.robots:
            positions.append(robot.pos)

        history.append(positions)

    assert sim.tick == 5

    return history


def test_simulation_determinism():
    history1 = run_simulation(2, 5)
    history2 = run_simulation(2, 5)

    assert len(history1) == 5
    assert len(history2) == 5

    assert history1 == history2


def test_blocked_first_move():
    grid = floor

    reserved = {
        (0, 3, 0): "1",
        (0, 4, 1): "1"
    }

    parked = {
        (0, 4): (1, "1")
    }

    path = space_time_astar(
        grid, (0, 4), (0, 1), reserved, parked, 50
    )

    assert path is None