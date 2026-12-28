def print_grid(grid, robots):
    for i in range(len(grid)):
        for j in range(len(grid[0])):
            symbol = grid[i][j]
            for robot in robots:
                if robot.pos == (i, j):
                    symbol = robot.name
                    break
            print(symbol, end=" ")
        print()
