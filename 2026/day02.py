
PATH = './inputs/02.txt'
COLORS = 'roygbv'


def dist(x, y):
    return (COLORS.index(y) - COLORS.index(x) - 1) % len(COLORS) + 1


def total_dist(line):
    total = 0
    pos = 'r'
    for c in line:
        total +=  dist(pos, c)
        pos = c
    return total 


def rearrange_for_max_dist(line):
    counts = {}
    for c in line:
        counts[c] = counts.get(c, 0) + 1

    new_order = 'r' + COLORS[:0:-1]
    return ''.join(c * counts.get(c, 0) for c in new_order)


if __name__ == '__main__':
    with open(PATH) as file:
        line = file.read().strip()

    print('part 1:', total_dist(line))
    print('part 2:', total_dist(rearrange_for_max_dist(line)))

