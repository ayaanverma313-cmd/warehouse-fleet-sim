import random
import pytest

from engine.state import Robot
from engine.scenarios import generate_robots, generate_goals


def test_same_seed():
    grid = [
        [".", ".", "."],
        [".", "#", "."]
    ]

    for seed in [7, 42, 123]:
        robots1 = generate_robots(grid, 3, random.Random(seed))
        robots2 = generate_robots(grid, 3, random.Random(seed))

        assert len(robots1) == len(robots2)

        for robot1, robot2 in zip(robots1, robots2):
            assert robot1.pos == robot2.pos


def test_too_many_robots():
    grid = [
        [".", "#"],
        [".", "."]
    ]

    with pytest.raises(ValueError):
        generate_robots(grid, 4, random.Random(42))


def test_robot_quantity():
    grid = [
        [".", ".", "."],
        [".", "#", "."]
    ]

    robots = generate_robots(grid, 2, random.Random(42))

    assert len(robots) == 2

    positions = set()

    for robot in robots:
        positions.add(robot.pos)

    assert len(positions) == len(robots)

    for robot in robots:
        r, c = robot.pos

        assert 0 <= r < len(grid)
        assert 0 <= c < len(grid[0])
        assert grid[r][c] == "."


def test_generate_goals():
    grid = [
        [".", ".", "."],
        [".", "#", "."]
    ]

    cells = [(0, 0), (0, 1), (0, 2), (1, 0), (1, 2)]
    rng = random.Random(42)

    robots = generate_robots(grid, 3, rng)
    goals = generate_goals(robots, cells, rng, grid)

    assert len(goals) == 3
    assert len(set(goals)) == len(goals)

    for robot, goal in zip(robots, goals):
        assert goal != robot.pos

        r, c = goal

        assert 0 <= r < len(grid)
        assert 0 <= c < len(grid[0])
        assert grid[r][c] == "."


def test_goals_reachable():
    grid = [
        [".", ".", "#"],
        ["#", "#", "#"],
        [".", ".", "."]
    ]

    cells = [(0, 0), (0, 1), (2, 0), (2, 1), (2, 2)]

    robots = [Robot("1", (0, 0))]
    rng = random.Random(42)

    goals = generate_goals(robots, cells, rng, grid)

    assert len(goals) == 1
    assert goals[0] == (0, 1)