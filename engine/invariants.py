from planners.bfs_astar import manhattan


def validate_names(robots):
    names = set()

    for robot in robots:
        if robot.name in names:
            raise ValueError("Duplicate Names!")

        names.add(robot.name)


def validate_position_map(grid, positions):
    occupied = set()

    for name in positions:
        r, c = positions[name]

        if not (0 <= r < len(grid) and 0 <= c < len(grid[0])):
            raise ValueError("Robot is not in the warehouse!")

        if grid[r][c] == "#":
            raise ValueError("Robot is in the wall!")

        if (r, c) in occupied:
            raise ValueError("Duplicate Positions!")

        occupied.add((r, c))


def validate_positions(grid, robots):
    validate_names(robots)

    positions = {}

    for robot in robots:
        positions[robot.name] = robot.pos

    validate_position_map(grid, positions)


def validate_transition(old_positions, next_positions):
    movements = set()

    if old_positions.keys() != next_positions.keys():
        raise ValueError("Robot IDs changed during movement!")

    for name in next_positions:
        old_pos = old_positions[name]
        new_pos = next_positions[name]

        if manhattan(old_pos, new_pos) > 1:
            raise ValueError("Teleportation!")

        if (new_pos, old_pos) in movements:
            raise ValueError("Edge swap detected!")

        movements.add((old_pos, new_pos))


def validate_movements(old_positions, robots):
    validate_names(robots)

    next_positions = {}

    for robot in robots:
        next_positions[robot.name] = robot.pos

    validate_transition(old_positions, next_positions)