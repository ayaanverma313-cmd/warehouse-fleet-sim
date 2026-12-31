from planners.bfs_astar import manhattan

def validate_positions(grid, robots):
    positions = set()
    names = set()

    for robot in robots:
        r, c = robot.pos
        positions.add(robot.pos)
        names.add(robot.name)
        if not (0<=(r)<len(grid) and 0<=c<len(grid[0])):
            raise ValueError("Robot is not in the warehouse!")
        elif grid[r][c]=='#':
            raise ValueError("Robot is in the wall!")
    if len(robots)!=len(positions):
        raise ValueError("Duplicate Positions!")
    elif len(names)!=len(robots):
        raise ValueError("Duplicate Names!")


def validate_movements(old_positions, robots):
    movements=set()
    for robot in robots:
        old_pos = old_positions[robot.name]
        new_pos = robot.pos

        if manhattan(old_pos, new_pos) > 1:
            raise ValueError("Teleportation!")

        if (new_pos,old_pos) in movements:
            raise ValueError("Edge swap detected!")

        movements.add(((old_pos),(new_pos)))