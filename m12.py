from time import time
from collections import defaultdict

INF = 1 << 31


def transform_row_col(x, y, z):
    assert x + y + z == 0
    return -x - y, x - y


def parse(data):
    grid = defaultdict(lambda: ".")
    for p in data[0].split(":"):
        r, c = transform_row_col(*map(int, p.split(",")))
        grid[r, c] = "#"
    return grid


def neighbours6(r, c):
    for rn, cn in [(r, c - 2), (r, c + 2), (r - 1, c - 1), (r - 1, c + 1), (r + 1, c - 1), (r + 1, c + 1)]:
        yield rn, cn


def find_largest_cave(grid):
    r_min, r_max = INF, -INF
    c_min, c_max = INF, -INF
    for r, c in grid.keys():
        r_min, r_max = min(r_min, r - 1), max(r_max, r + 1)
        c_min, c_max = min(c_min, c - 2), max(c_max, c + 2)
    if (r_min + c_min) & 1:
        r_min -= 1
    if (r_max + c_max) & 1:
        r_max += 1

    largest_cave = set()
    seen = set()
    for r in range(r_min, r_max + 1):
        for c in range(c_min, c_max + 1):
            if (r + c) & 1 or grid[r, c] == "#" or (r, c) in seen:
                continue
            todo = [(r, c)]
            cave = {(r, c)}
            for rr, cc in todo:
                for rn, cn in neighbours6(rr, cc):
                    if r_min <= rn <= r_max and c_min <= cn <= c_max:
                        if grid[rn, cn] == "." and (rn, cn) not in cave:
                            cave.add((rn, cn))
                            todo.append((rn, cn))
            seen.update(cave)
            if (r_min, c_min) not in cave and len(cave) > len(largest_cave):
                largest_cave = cave
    return largest_cave


def solve1(grid):
    return len(find_largest_cave(grid))


def calc_max_dist(r, c, cave):
    todo = [(r, c)]
    seen = {(r, c)}
    max_dist = 0
    while True:
        todo_next = []
        for rr, cc in todo:
            for rn, cn in neighbours6(rr, cc):
                if (rn, cn) in cave and (rn, cn) not in seen:
                    seen.add((rn, cn))
                    todo_next.append((rn, cn))
        if not todo_next:
            return max_dist
        todo = todo_next
        max_dist += 1


def solve23(grid):
    largest_cave = find_largest_cave(grid)
    res_max, res_min = 0, INF
    for r, c in largest_cave:
        max_dist = calc_max_dist(r, c, largest_cave)
        res_max = max(res_max, max_dist)
        res_min = min(res_min, max_dist)
    return res_max, res_min


# ********************************* part 1
time_start = time()
INPUT_FILE = "./data/m12.txt"
data = [line.rstrip('\n') for line in open(INPUT_FILE, "r")]

ans1 = solve1(parse(data))

print(f"part 1: {ans1}  ({time() - time_start:.3f}s)")

# ********************************* part 2 + 3
time_start = time()

ans2, ans3 = solve23(parse(data))

print(f"part 2: {ans2}")
print(f"part 3: {ans3}  ({time() - time_start:.3f}s)")
