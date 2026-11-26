from time import time
from collections import defaultdict
from heapq import heappush, heappop

INF = 1 << 31


def parse(data):
    grid = defaultdict(lambda: INF)
    rs, cs = -1, -1
    re, ce = -1, -1
    for r, row in enumerate(data):
        for c, v in enumerate(row.split()):
            if v == "^":
                rs, cs = r, c
                grid[r, c] = 0
            elif v == "*":
                re, ce = r, c
                grid[r, c] = 0
            else:
                grid[r, c] = int(v)
    return grid, rs, cs, re, ce


def neighbours8(r, c):
    for rn, cn in [(r - 1, c), (r + 1, c), (r, c - 1), (r, c + 1), (r - 1, c - 1), (r - 1, c + 1), (r + 1, c - 1),
                   (r + 1, c + 1)]:
        yield rn, cn


def solve1(grid, rs, cs, re, ce):
    t = 0
    todo = [(rs, cs)]
    seen = {(rs, cs)}
    while todo:
        todo_next = []
        for r, c in todo:
            if (r, c) == (re, ce):
                return t
            for rn, cn in neighbours8(r, c):
                if (rn, cn) not in seen and abs(grid[r, c] - grid[rn, cn]) <= 1:
                    seen.add((rn, cn))
                    todo_next.append((rn, cn))
        todo = todo_next
        t += 1
    return -1


def solve2(grid, rs, cs, re, ce):
    dist = defaultdict(lambda: INF)
    dist[re, ce] = 0
    pq = [(0, re, ce)]
    while pq:
        t, r, c = heappop(pq)
        if (r, c) == (rs, cs):
            return t
        for rn, cn in neighbours8(r, c):
            if abs(grid[r, c] - grid[rn, cn]) > 1:
                continue
            if grid[rn, cn] > grid[r, c]:
                tn = t + 5
            else:
                tn = t + 1
            if tn < dist[rn, cn]:
                dist[rn, cn] = tn
                heappush(pq, (tn, rn, cn))
    return -1


# ********************************* part 1
time_start = time()
INPUT_FILE = "./data/m09.txt"
data = [line.rstrip('\n') for line in open(INPUT_FILE, "r")]

ans1 = solve1(*parse(data))

print(f"part 1: {ans1}  ({time() - time_start:.3f}s)")

# ********************************* part 2
time_start = time()

ans2 = solve2(*parse(data))

print(f"part 2: {ans2}  ({time() - time_start:.3f}s)")
