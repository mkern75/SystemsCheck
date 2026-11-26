from time import time
from collections import defaultdict


def parse(data):
    grid = defaultdict(lambda: ".")
    for part in data[0].split(":"):
        x, y = map(int, part.split(","))
        grid[x, y] = "#"
    r_min = min(r for r, _ in grid)
    r_max = max(r for r, _ in grid)
    c_min = min(c for _, c in grid)
    c_max = max(c for _, c in grid)
    return grid, r_min, r_max, c_min, c_max


def neighbours8(r, c):
    for rn, cn in [(r - 1, c), (r + 1, c), (r, c - 1), (r, c + 1), (r - 1, c - 1), (r - 1, c + 1), (r + 1, c - 1),
                   (r + 1, c + 1)]:
        yield rn, cn


def neighbours4(r, c):
    for rn, cn in [(r - 1, c), (r + 1, c), (r, c - 1), (r, c + 1)]:
        yield rn, cn


def solve(grid, r_min, r_max, c_min, c_max):
    res1, res2 = 0, 0
    seen = set()
    for r in range(r_min, r_max + 1):
        for c in range(c_min, c_max + 1):
            if grid[r, c] == "." or (r, c) in seen:
                continue
            seen.add((r, c))
            island = [(r, c)]
            for rr, cc in island:
                for rn, cn in neighbours4(rr, cc):
                    if grid[rn, cn] == ".":
                        res2 += 1
                for rn, cn in neighbours8(rr, cc):
                    if grid[rn, cn] == "#" and (rn, cn) not in seen:
                        seen.add((rn, cn))
                        island.append((rn, cn))
            res1 += 1
    return res1, res2


# ********************************* part 1 + 2
time_start = time()
INPUT_FILE = "./data/m13.txt"
data = [line.rstrip('\n') for line in open(INPUT_FILE, "r")]

ans1, ans2 = solve(*parse(data))

print(f"part 1: {ans1}")
print(f"part 2: {ans2}  ({time() - time_start:.3f}s)")
