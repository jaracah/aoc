
'''
to be a square: 
    tl bl y val is same and
    tr br y val is same and
    tl tr x val is same and
    bl br x val is same
'''


PATH = './inputs/03.txt'


def count_squares_from(grid, x, y):
    '''top-left corner == (x, y)'''
    m, n = len(grid), len(grid[0])
    return sum(
        grid[x + d][y] == '#' and grid[x][y + d] == '#' and grid[x + d][y + d] == '#'
        for d in range(1, min(m - x, n - y))
    )


def count_squares(grid):
    return sum(
        count_squares_from(grid, x, y)
        for x, row in enumerate(grid)
        for y, c in enumerate(row)
        if c == '#'
    )

if __name__ == '__main__':
    with open(PATH) as f:
        grid = f.read().split()

    print('part 1:', count_squares(grid))
