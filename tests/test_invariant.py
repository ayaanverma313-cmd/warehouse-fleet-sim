import pytest

from engine.state import Robot
from engine.invariants import validate_positions, validate_movements
from engine.simulator import Simulator

grid = [
    [".", ".", "."],
    [".", "#", "."],
    [".", ".", "."]
]


def test_out_of_bounds():
    robots = [Robot("1", (3, 0))]

    with pytest.raises(ValueError, match="Robot is not in the warehouse!"):
        validate_positions(grid, robots)


def test_wall_collision():
    robots = [Robot("1", (1, 1))]

    with pytest.raises(ValueError, match="Robot is in the wall!"):
        validate_positions(grid, robots)


def test_duplicate_positions():
    r1 = Robot("1", (0, 0))
    r2 = Robot("2", (0, 0))

    robots = [r1, r2]

    with pytest.raises(ValueError, match="Duplicate Positions!"):
        validate_positions(grid, robots)


def test_duplicate_names():
    r1 = Robot("1", (0, 0))
    r2 = Robot("1", (0, 2))

    robots = [r1, r2]

    with pytest.raises(ValueError, match="Duplicate Names!"):
        validate_positions(grid, robots)


def test_teleportation():
    old_positions = {
        "1": (0, 0)
    }

    robots = [Robot("1", (0, 2))]

    with pytest.raises(ValueError, match="Teleportation!"):
        validate_movements(old_positions, robots)


def test_edge_swap():
    old_positions = {
        "1": (0, 0),
        "2": (0, 1)
    }

    r1 = Robot("1", (0, 1))
    r2 = Robot("2", (0, 0))

    robots = [r1, r2]

    with pytest.raises(ValueError, match="Edge swap detected!"):
        validate_movements(old_positions, robots)

def test_invalid_move_preserves_state():
    grid = [
        [".", ".", "."],
        [".", ".", "."]
    ]

    r1 = Robot("1", (0, 0))
    r2 = Robot("2", (1, 0))

    r1.set_path([(0, 0), (0, 1)])
    r2.set_path([(1, 0), (1, 2)])

    sim = Simulator(grid, [r1, r2])

    with pytest.raises(ValueError, match="Teleportation!"):
        sim.step()

    assert r1.pos == (0, 0)
    assert r2.pos == (1, 0)

    assert list(r1.path) == [(0, 1)]
    assert list(r2.path) == [(1, 2)]

    assert sim.tick == 0
    assert sim.events == []