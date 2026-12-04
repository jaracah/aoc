
PATH = './inputs/01.txt'


def read_counts(path):
    counts = {}
    with open(path) as f:
        for line in f:
            num = int(line)
            counts[num] = counts.get(num, 0) + 1
    return counts


def get_buckets(counts):
    buckets = [[] for _ in range(max(counts.values()) + 1)]
    for num, count in counts.items():
        buckets[count].append(num)
    return buckets


def get_k(buckets, k):
    items = []
    for bucket in buckets:
        for num in bucket:
            items.append(num)
            if len(items) == k:
                return items 
    return items 


def get_product(nums):
    product  = 1
    for n in nums:
        product *= n
    return product 


if __name__ == '__main__':
    counts = read_counts(PATH)
    buckets = get_buckets(counts)

    top = get_k(buckets[::-1], 3)
    bottom = get_k(buckets, 3)

    print('part 1:', top, 'product =', get_product(top))
    print('part 2:', bottom, 'product =', get_product(bottom))

