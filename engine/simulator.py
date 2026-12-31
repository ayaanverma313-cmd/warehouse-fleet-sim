from engine.invariants import validate_positions, validate_movements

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


def move_all_robots(robots):
    next_positions = {}

    for robot in robots:
        next_positions[robot.name] = robot.next_position()

    for i in range(len(robots)):
        for j in range(i + 1, len(robots)):
            robot1 = robots[i]
            robot2 = robots[j]

            next1 = next_positions[robot1.name]
            next2 = next_positions[robot2.name]

            if next1 == next2:
                raise RuntimeError(
                    f"Vertex collision between Robot {robot1.name} "
                    f"and Robot {robot2.name}"
                )

            if next1 == robot2.pos and next2 == robot1.pos:
                raise RuntimeError(
                    f"Edge swap between Robot {robot1.name} "
                    f"and Robot {robot2.name}"
                )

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

        move_all_robots(self.robots)
        validate_positions(self.grid, self.robots)
        validate_movements(old_positions, self.robots)
        self.tick += 1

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