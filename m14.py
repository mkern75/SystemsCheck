from time import time
from collections import defaultdict


class DSU:
    def __init__(self, n: int):
        self._parent = list(range(n))

    def find(self, x: int) -> int:
        parent = self._parent
        y = x
        while x != parent[x]:
            x = parent[x]
        while y != x:
            parent[y], y = x, parent[y]
        return x

    def unite(self, x: int, y: int) -> bool:
        x = self.find(x)
        y = self.find(y)
        if x == y:
            return False
        self._parent[y] = x
        return True


def idx(r, c, n_cols):
    return r * n_cols + c


def parse(data):
    grid = [list(map(int, data[r].split())) for r, line in enumerate(data)]
    return len(grid), len(grid[0]), grid


# S and E only
def neighbours2(r, c, n_rows, n_cols):
    for rn, cn in [(r + 1, c), (r, c + 1)]:
        if 0 <= rn < n_rows and 0 <= cn < n_cols:
            yield rn, cn


# S, SE, E and NE only
def neighbours4(r, c, n_rows, n_cols):
    for rn, cn in [(r + 1, c), (r, c + 1), (r - 1, c + 1), (r + 1, c + 1)]:
        if 0 <= rn < n_rows and 0 <= cn < n_cols:
            yield rn, cn


def solve1(n_rows, n_cols, grid):
    ans = 0
    for r in range(n_rows):
        for c in range(n_cols):
            for rn, cn in neighbours2(r, c, n_rows, n_cols):
                if (grid[r][c] >= 0) != (grid[rn][cn] >= 0):
                    ans += 1
    return ans


def solve2(n_rows, n_cols, grid):
    h_max = max(max(row) for row in grid)
    comps = set()
    for h in range(h_max + 1):
        dsu = DSU(n_rows * n_cols)
        for r in range(n_rows):
            for c in range(n_cols):
                for rn, cn in neighbours4(r, c, n_rows, n_cols):
                    if grid[r][c] >= h and grid[rn][cn] >= h:
                        dsu.unite(idx(r, c, n_cols), idx(rn, cn, n_cols))
                for rn, cn in neighbours2(r, c, n_rows, n_cols):
                    if grid[r][c] < h and grid[rn][cn] < h:
                        dsu.unite(idx(r, c, n_cols), idx(rn, cn, n_cols))
        dsu_comps = defaultdict(list)
        for i in range(n_rows * n_cols):
            dsu_comps[dsu.find(i)].append(i)
        for r in range(n_rows):
            for c in range(n_cols):
                i = idx(r, c, n_cols)
                if i == dsu.find(i):
                    if grid[r][c] >= h or (grid[r][c] < h and i != dsu.find(idx(0, 0, n_cols))):
                        comps.add(tuple(sorted(dsu_comps[i])))
    return len(comps)


# ********************************* part 1
time_start = time()
INPUT_FILE = "./data/m14.txt"
data = [line.rstrip('\n') for line in open(INPUT_FILE, "r")]

ans1 = solve1(*parse(data))

print(f"part 1: {ans1}  ({time() - time_start:.3f}s)")

# ********************************* part 2
time_start = time()

ans2 = solve2(*parse(data))

print(f"part 2: {ans2}  ({time() - time_start:.3f}s)")
