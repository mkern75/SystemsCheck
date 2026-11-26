from time import time
from collections import defaultdict
from heapq import heappush, heappop

INF = 1 << 31


def parse(data):
    R, C = len(data), len(data[0])
    grid = defaultdict(lambda: "#")
    for r, row in enumerate(data):
        for c, char in enumerate(row):
            grid[r, c] = char
    return R, C, grid


def neighbours4(r, c):
    for rn, cn in [(r - 1, c), (r + 1, c), (r, c - 1), (r, c + 1)]:
        yield rn, cn


def neighbours8(r, c):
    for rn, cn in [(r - 1, c), (r + 1, c), (r, c - 1), (r, c + 1), (r - 1, c - 1), (r - 1, c + 1), (r + 1, c - 1),
                   (r + 1, c + 1)]:
        yield rn, cn


def solve1(R, C, grid):
    t = 0
    todo = [(0, 0)]
    seen = {(0, 0)}
    while todo:
        todo_next = []
        for r, c in todo:
            if (r, c) == (R - 1, C - 1):
                return t
            for rn, cn in neighbours4(r, c):
                if grid[rn, cn] != "#":
                    if (rn, cn) not in seen:
                        todo_next.append((rn, cn))
                        seen.add((rn, cn))
        todo = todo_next
        t += 1


def solve2(R, C, grid):
    cost = defaultdict(lambda: 1)
    for r in range(R):
        for c in range(C):
            if grid[r, c] == "#":
                for rn, cn in neighbours8(r, c):
                    cost[rn, cn] = 2

    best = defaultdict(lambda: INF)
    best[0, 0] = 0
    pq = [(0, 0, 0)]
    while pq:
        d, r, c = heappop(pq)
        if (r, c) == (R - 1, C - 1):
            return d
        for rn, cn in neighbours4(r, c):
            if grid[rn, cn] == "#":
                continue
            dn = d + cost[rn, cn]
            if dn < best[rn, cn]:
                heappush(pq, (dn, rn, cn))
                best[rn, cn] = dn
    return -1


# ********************************* part 1
time_start = time()
INPUT_FILE = "./data/m02.txt"
data = [line.rstrip('\n') for line in open(INPUT_FILE, "r")]

ans1 = solve1(*parse(data))

print(f"part 1: {ans1}  ({time() - time_start:.3f}s)")

# ********************************* part 2
time_start = time()

ans2 = solve2(*parse(data))

print(f"part 2: {ans2}  ({time() - time_start:.3f}s)")
