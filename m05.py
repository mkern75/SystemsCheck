from time import time
import re
from collections import defaultdict

INF = 1 << 31


def parse(data):
    grid = defaultdict(lambda: ".")
    rectangles = []
    for line in data:
        n = list(map(int, re.findall(r"-?\d+", line)))
        for x in range(n[0], n[2] + 1):
            grid[x, n[1]] = "#"
            grid[x, n[5]] = "#"
        for y in range(n[3], n[5] + 1):
            grid[n[0], y] = "#"
            grid[n[2], y] = "#"
        rectangles.append((n[0], n[1], n[4], n[5]))
    return grid, rectangles


def neighbours8(x, y):
    for xn, yn in [(x - 1, y), (x + 1, y), (x, y - 1), (x, y + 1), (x - 1, y - 1), (x - 1, y + 1), (x + 1, y + 1),
                   (x + 1, y - 1)]:
        yield xn, yn


def solve1(grid):
    x_min, x_max = INF, 0
    y_min, y_max = INF, 0
    for x, y in grid.keys():
        if grid[x, y] == "#":
            x_min = min(x_min, x - 1)
            x_max = max(x_max, x + 1)
            y_min = min(y_min, y - 1)
            y_max = max(y_max, y + 1)

    todo = [(x_min, y_min)]
    seen = {(x_min, y_min)}
    border = set()
    for x, y in todo:
        for xn, yn in neighbours8(x, y):
            if xn < x_min or xn > x_max or yn < y_min or yn > y_max:
                continue
            if grid[xn, yn] == "#":
                border.add((xn, yn))
            else:
                if not (xn, yn) in seen:
                    seen.add((xn, yn))
                    todo.append((xn, yn))
    return len(border)


def overlaps(r1, r2):
    x11, y11, x12, y12 = r1
    x21, y21, x22, y22 = r2
    for x in range(x11, x12 + 1):
        for y in range(y11, y12 + 1):
            if x21 <= x <= x22 and y21 <= y <= y22:
                return True
    return False


def find_group(rectangle, groups):
    for i, group in enumerate(groups):
        for r in group:
            if overlaps(rectangle, r):
                return i
    return -1


def manhattan(loc1, loc2):
    return abs(loc1[0] - loc2[0]) + abs(loc1[1] - loc2[1])


def tsp(points):
    n = len(points)
    dist = [[INF] * n for _ in range(n)]
    for i in range(n):
        for j in range(n):
            if i != j:
                dist[i][j] = manhattan(points[i], points[j])

    # DFS
    dist_closest = [min(dist[i]) for i in range(n)]
    shortest_path = INF

    stack = [([0], 0, sum(dist_closest))]

    while stack:
        path_so_far, dist_so_far, min_dist_remain = stack.pop()

        if dist_so_far + min_dist_remain >= shortest_path:
            continue

        if len(path_so_far) == n:
            shortest_path = min(shortest_path, dist_so_far + dist[path_so_far[-1]][0])
            continue

        curr = path_so_far[-1]
        for nxt in range(n):
            if nxt == curr or nxt in path_so_far:
                continue
            stack.append((path_so_far + [nxt], dist_so_far + dist[curr][nxt], min_dist_remain - dist_closest[curr]))

    return shortest_path


def solve2(grid, rectangles):
    groups = []
    for rectangle in rectangles:
        i = find_group(rectangle, groups)
        if i == -1:
            groups.append([rectangle])
        else:
            groups[i].append(rectangle)

    points = [(0, 0)]
    for group in groups:
        group.sort(key=lambda loc: (loc[1], loc[0]))
        points.append(group[0][:2])

    return solve1(grid) + tsp(points)


# ********************************* part 1
time_start = time()
INPUT_FILE = "./data/m05.txt"
data = [line.rstrip('\n') for line in open(INPUT_FILE, "r")]

grid, rectangles = parse(data)

ans1 = solve1(grid)

print(f"part 1: {ans1}  ({time() - time_start:.3f}s)")

# ********************************* part 2
time_start = time()

ans2 = solve2(grid, rectangles)

print(f"part 2: {ans2}  ({time() - time_start:.3f}s)")
