import pytest
from engine.state import Robot
from engine.simulator import reserve_path, move_all_robots
from engine.grid import floor
from planners.bfs_astar import manhattan, bfs, astar,space_time_astar

def test_manhattan():
    assert manhattan((0, 0), (3, 4)) == 7
    assert manhattan((5,3),(2,1))==5
    assert manhattan((4,4),(4,4))==0

@pytest.mark.parametrize("algorithm", [bfs, astar])
def test_shortest_path(algorithm):
    grid = [
        [".", ".", "."],
        [".", "#", "."],
        [".", ".", "."]
    ]

    start = (0, 0)
    goal = (2, 2)

    path = algorithm(grid, start, goal)
    assert path is not None
    assert path[0] == start
    assert path[-1] == goal
    assert len(path) == 5
    for r, c in path:
            assert 0 <= r < len(grid)
            assert 0 <= c < len(grid[0])
            assert grid[r][c] != "#"
    
    for i in range(len(path)-1):
        assert manhattan(path[i], path[i+1]) == 1

@pytest.mark.parametrize("algorithm", [bfs, astar])
def test_unreachable_goal(algorithm):
    grid =[
        [".", ".", "."],
        ["#", "#", "#"],
        [".", ".", "."]
    ]
    start=(0,0)
    goal=(2,2)
    path = algorithm(grid, start, goal)
    assert path is None

def test_safe_goal_parking():
    reserved={}
    parked={}
    grid =[
            [".", ".", "."],
            ["#", ".", "#"],
            [".", ".", "."]
        ]
    max_time=50
    start1=(0,0)
    goal1=(2,2)
    path1=space_time_astar(grid, start1, goal1, reserved, parked, max_time)
    assert path1 is not None
    r1 = Robot("1", start1)
    r1.set_path(path1)
    reserve_path(r1, reserved, parked)

    start2=(2,0)
    goal2=(2,1)
    path2=space_time_astar(grid, start2, goal2, reserved, parked, max_time)
    assert path2 is not None
    r2 = Robot("2", start2)
    r2.set_path(path2)
    reserve_path(r2, reserved, parked)
    assert path1==[(0,0),(0,1),(1,1),(2,1),(2,2)]
    assert path2==[(2,0),(2,1),(2,1),(2,0),(2,1)]


def test_wait():
    grid = [[".", ".", "."]]
    reserved = {(0, 1, 1): "A"}
    parked = {}

    path = space_time_astar(grid, (0, 0), (0, 2), reserved, parked, 50)

    assert path == [(0,0), (0,0), (0,1), (0,2)]

def test_edge_swap():
    grid = [[".", "."]]

    reserved = {
        (0,0,0): "A",
        (0,1,1): "A"
    }

    parked = {(0,1): (1, "A")}
    path=space_time_astar(grid, (0, 1), (0, 0), reserved, parked, 50)
    assert path is None

def test_parked_robot():
    grid = [[".", ".", "."]]
    reserved = {}
    parked = {(0,1): (0, "A")}
    path=space_time_astar(grid, (0, 2), (0, 0), reserved, parked, 50)
    assert path is None

def test_parked_robot_detour():
    grid = [
        [".", ".", "."],
        [".",".","."],
        [".",".","."]
    ]
    reserved = {}
    parked = {(0,1): (0, "A")}
    path=space_time_astar(grid, (0, 2), (0, 0), reserved, parked, 50)
    assert path == [(0, 2), (1, 2), (1, 1), (1, 0), (0, 0)]

def test_doorway():
    r1=Robot("1",(0,0))
    r2=Robot("2",(2,4))
    reserved={}
    parked={}
    grid = floor
    goal1 = (3,1)
    goal2 = (0,3)
    p1=space_time_astar(grid, r1.pos, goal1, reserved, parked, 50)
    assert p1 is not None
    r1.set_path(p1)
    reserve_path(r1, reserved, parked)
    p2=space_time_astar(grid, r2.pos, goal2, reserved, parked, 50)
    assert p2 is not None
    r2.set_path(p2)
    reserve_path(r2, reserved, parked)
    robots = [r1, r2]
    for i in range(8):
        move_all_robots(robots)
    assert r1.pos == goal1
    assert r2.pos == goal2
    assert len(r1.path) == 0
    assert len(r2.path) == 0
