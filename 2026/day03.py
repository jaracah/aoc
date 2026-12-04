
PATH = './inputs/03.txt'


def count_horizontal_squares_from(grid, x, y):
    '''top-left corner == (x, y)'''
    m, n = len(grid), len(grid[0])
    return sum(
        grid[x + d][y] == '#' and grid[x][y + d] == '#' and grid[x + d][y + d] == '#'
        for d in range(1, min(m - x, n - y))
    )


def count_horizontal_squares(grid):
    return sum(
        count_horizontal_squares_from(grid, x, y)
        for x, row in enumerate(grid)
        for y, c in enumerate(row)
        if c == '#'
    )


def count_all_squares(grid):
    trees = {
        (x, y) 
        for x, row in enumerate(grid)
        for y, c in enumerate(row) 
        if c == '#'
    }

    count = 0

    for x1, y1 in trees:
        for x2, y2 in trees:
            dx, dy = x2 - x1, y2 - y1
            if dx > 0 and dy >= 0 \
               and (x2 - dy, y2 + dx) in trees \
               and (x1 - dy, y1 + dx) in trees:
                count += 1
    return count


if __name__ == '__main__':
    with open(PATH) as f:
        grid = f.read().split()

    print('part 1:', count_horizontal_squares(grid))
    print('part 2:', count_all_squares(grid))

