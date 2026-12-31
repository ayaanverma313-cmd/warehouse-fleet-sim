from engine.invariants import (
    validate_names,
    validate_positions,
    validate_position_map,
    validate_transition
)


def reserve_path(robot, reserved, parked):
    r, c = robot.pos

    if (r, c, 0) in reserved:
        raise ValueError("Starting position already reserved")

    reserved[(r, c, 0)] = robot.name

    t = 0

    for position in robot.path:
        t += 1
        r, c = position

        if (r, c, t) in reserved:
            raise ValueError("Reservation conflict detected")

        reserved[(r, c, t)] = robot.name

    if (r, c) in parked:
        raise ValueError("Parking position already occupied")

    parked[(r, c)] = (t, robot.name)


def move_all_robots(robots, grid=None):
    validate_names(robots)

    old_positions = {}
    next_positions = {}

    for robot in robots:
        old_positions[robot.name] = robot.pos
        next_positions[robot.name] = robot.next_position()

    # Validate destinations before moving
    if grid is not None:
        validate_position_map(grid, next_positions)

    else:
        occupied = set()

        for position in next_positions.values():
            if position in occupied:
                raise ValueError("Duplicate Positions!")

            occupied.add(position)

    # Check teleportation and edge swaps
    validate_transition(old_positions, next_positions)

    # Execute only after all checks succeed
    for robot in robots:
        robot.move()


class Simulator:
    def __init__(self, grid, robots):
        self.grid = grid
        self.robots = robots
        self.tick = 0
        self.events = []

        validate_positions(self.grid, self.robots)

    def step(self):
        old_positions = {}
        had_path = {}

        for robot in self.robots:
            old_positions[robot.name] = robot.pos
            had_path[robot.name] = len(robot.path) > 0

        # Validate and execute movement
        move_all_robots(self.robots, self.grid)

        self.tick += 1

        # Record events
        for robot in self.robots:

            if old_positions[robot.name] != robot.pos:
                action = "MOVE"

            elif had_path[robot.name]:
                action = "WAIT"

            else:
                action = "IDLE"

            event = {
                "tick": self.tick,
                "robot": robot.name,
                "action": action,
                "from": old_positions[robot.name],
                "to": robot.pos
            }

            self.events.append(event)