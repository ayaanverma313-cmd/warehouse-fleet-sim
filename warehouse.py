import random

from engine.grid import floor
from engine.scenarios import generate_robots, generate_goals
from engine.simulator import reserve_path, Simulator
from planners.bfs_astar import space_time_astar
from viz.renderer import print_grid


def main():
    seed = 42
    robot_count = 2
    max_time = 50
    max_ticks = 50

    rng = random.Random(seed)

    cells = []

    for r in range(len(floor)):
        for c in range(len(floor[0])):
            if floor[r][c] == ".":
                cells.append((r, c))

    robots = generate_robots(floor, robot_count, rng)
    goals = generate_goals(robots, cells, rng, floor)

    reserved = {}
    parked = {}

    print("Seed:", seed)

    for robot, goal in zip(robots, goals):
        print(f"\nRobot {robot.name}: {robot.pos} -> {goal}")

        path = space_time_astar(
            floor,
            robot.pos,
            goal,
            reserved,
            parked,
            max_time
        )

        if path is None:
            print(f"No safe path found for Robot {robot.name}.")
            return

        robot.set_path(path)
        reserve_path(robot, reserved, parked)

        print("Path:", path)

    sim = Simulator(floor, robots)

    print(f"\n--- Tick {sim.tick} ---")
    print_grid(sim.grid, sim.robots)

    while any(len(robot.path) > 0 for robot in sim.robots):
        if sim.tick >= max_ticks:
            print("Simulation timed out!")
            return

        sim.step()

        print(f"\n--- Tick {sim.tick} ---")
        print_grid(sim.grid, sim.robots)

    if all(robot.pos == goal for robot, goal in zip(robots, goals)):
        print("\nAll robots reached their destinations!")
        print("Total ticks:", sim.tick)
    else:
        print("\nSome robots did not reach their destinations.")


if __name__ == "__main__":
    main()