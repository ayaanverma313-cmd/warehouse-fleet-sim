from collections import deque
import heapq
from engine.grid import get_neighbors


def manhattan(a, b):
    row_distance = abs(a[0] - b[0])
    col_distance = abs(a[1] - b[1])
    return row_distance + col_distance


def reconstruct_path(came_from, goal):
    if goal not in came_from:
        return None

    path = []
    cell = goal

    while cell is not None:
        path.append(cell)
        cell = came_from[cell]

    return path[::-1]


def bfs(grid, start, goal):
    q = deque([start])
    came_from = {start: None}

    while q:
        current = q.popleft()

        if current == goal:
            break

        for neighbor in get_neighbors(grid, current):
            if neighbor in came_from:
                continue

            came_from[neighbor] = current
            q.append(neighbor)

    return reconstruct_path(came_from, goal)


def astar(grid, start, goal):
    pq = []
    heapq.heappush(pq, (manhattan(start, goal), start))
    came_from = {start: None}
    g_score = {start: 0}

    while pq:
        f, current = heapq.heappop(pq)

        if current == goal:
            break

        for neighbor in get_neighbors(grid, current):
            new_g = g_score[current] + 1

            if neighbor not in g_score or new_g < g_score[neighbor]:
                g_score[neighbor] = new_g
                came_from[neighbor] = current

                h = manhattan(neighbor, goal)
                new_f = new_g + h

                heapq.heappush(pq, (new_f, neighbor))

    return reconstruct_path(came_from, goal)


def space_time_astar(grid, start, goal, reserved, parked, max_time):
    pq = []
    start_state = (start[0], start[1], 0)

    if start_state in reserved:
        return None

    if start in parked and parked[start][0] <= 0:
        return None

    if goal in parked:
        return None

    heapq.heappush(pq, (manhattan(start, goal), start_state))
    came_from = {start_state: None}
    goal_state = None

    last_visit = -1

    for r, c, tick in reserved:
        if (r, c) == goal:
            last_visit = max(last_visit, tick)

    while pq:
        f, (r, c, t) = heapq.heappop(pq)
        current = (r, c)

        if current == goal and t > last_visit:
            goal_state = (r, c, t)
            break

        if t >= max_time:
            continue

        possible = get_neighbors(grid, current)
        possible.append(current)

        for neighbor in possible:
            nr, nc = neighbor
            nt = t + 1
            next_state = (nr, nc, nt)

            if next_state in reserved:
                continue

            if neighbor in parked:
                parking_time = parked[neighbor][0]

                if nt >= parking_time:
                    continue

            robot1 = reserved.get((nr, nc, t))
            robot2 = reserved.get((r, c, nt))

            if robot1 is not None and robot1 == robot2:
                continue

            if next_state in came_from:
                continue

            came_from[next_state] = (r, c, t)

            h = manhattan(neighbor, goal)
            new_f = nt + h

            heapq.heappush(pq, (new_f, next_state))

    if goal_state is None:
        return None

    timed_path = reconstruct_path(came_from, goal_state)
    path = []

    for state in timed_path:
        r, c, t = state
        path.append((r, c))

    return path
