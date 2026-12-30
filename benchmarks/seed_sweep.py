import random

from engine.grid import small_floor, medium_floor, open_floor
from engine.grid import get_free_cells
from engine.scenarios import generate_robots, generate_goals
from engine.simulator import reserve_path
from planners.bfs_astar import space_time_astar


def try_seed(seed, count, grid, max_time=50):
    rng = random.Random(seed)

    cells = get_free_cells(grid)

    robots = generate_robots(grid, count, rng)
    goals = generate_goals(robots, cells, rng, grid)

    reserved = {}
    parked = {}

    for robot, goal in zip(robots, goals):

        path = space_time_astar(
            grid,
            robot.pos,
            goal,
            reserved,
            parked,
            max_time
        )

        if path is None:
            return False

        robot.set_path(path)
        reserve_path(robot, reserved, parked)

    return True


def run_benchmark(grid, counts, total_seeds):
    cells = get_free_cells(grid)
    free_cells = len(cells)

    print("Rows:", len(grid))
    print("Columns:", len(grid[0]))
    print("Walkable cells:", free_cells)
    print("Seeds per configuration:", total_seeds)
    print()

    for count in counts:

        success = 0
        failed = 0

        density = count / free_cells * 100

        for seed in range(total_seeds):

            if try_seed(seed, count, grid):
                success += 1
            else:
                failed += 1

        success_rate = success / total_seeds * 100

        print("Robots:", count)
        print(f"Fleet density: {density:.2f}%")
        print("Successful scenarios:", success)
        print("Failed scenarios:", failed)
        print(f"Success rate: {success_rate:.2f}%")
        print()


if __name__ == "__main__":

    total_seeds = 10

    print("=" * 40)
    print("SMALL WAREHOUSE")
    print("=" * 40)

    run_benchmark(
        small_floor,
        [1, 2, 3, 4, 5, 6],
        total_seeds
    )

    print("=" * 40)
    print("OPEN WAREHOUSE")
    print("=" * 40)

    run_benchmark(
        open_floor,
        [1, 4, 8, 12, 16, 20],
        total_seeds
    )

    print("=" * 40)
    print("MEDIUM WAREHOUSE")
    print("=" * 40)

    run_benchmark(
        medium_floor,
        [1, 5, 10, 15, 20, 25],
        total_seeds
    )