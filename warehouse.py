from engine.state import Robot
from engine.grid import floor
from engine.simulator import reserve_path, move_all_robots
from planners.bfs_astar import bfs, astar, space_time_astar
from viz.renderer import print_grid


def main():
    start = (0, 0)
    goal = (3, 1)

    print("BFS Path:", bfs(floor, start, goal))
    print("A* Path:", astar(floor, start, goal))

    r1 = Robot("1", (0, 0))
    r2 = Robot("2", (2, 4))

    robots = [r1, r2]

    goal1 = (3, 1)
    goal2 = (0, 3)

    reserved = {}
    parked = {}

    max_time = 50
    max_ticks = 50

    path1 = space_time_astar(
        floor, r1.pos, goal1, reserved, parked, max_time
    )

    if path1 is None:
        raise ValueError("No path found for Robot 1 within the time limit")

    r1.set_path(path1)
    reserve_path(r1, reserved, parked)

    path2 = space_time_astar(
        floor, r2.pos, goal2, reserved, parked, max_time
    )

    if path2 is None:
        raise ValueError("No path found for Robot 2 within the time limit")

    r2.set_path(path2)
    reserve_path(r2, reserved, parked)

    print("\nRobot 1 Path:", path1)
    print("Robot 2 Path:", path2)

    print("\nReserved:", reserved)
    print("Parked:", parked)

    tick = 0

    print(f"\n--- Tick {tick} ---")
    print_grid(floor, robots)

    while any(len(robot.path) > 0 for robot in robots):

        if tick >= max_ticks:
            print("Simulation timed out!")
            break

        tick += 1

        move_all_robots(robots)

        print(f"\n--- Tick {tick} ---")
        print_grid(floor, robots)

    if r1.pos == goal1 and r2.pos == goal2:
        print("\nAll robots reached their destinations!")
        print("Total ticks:", tick)


if __name__ == "__main__":
    main()
