from time import time
import re


def nums(s: str) -> list[int]:
    return list(map(int, re.findall(r"-?\d+", s)))


def parse(data):
    return [tuple(nums(line)) for line in data]


def solve1(asteroids, r_ship=0, c_ship=0, dr_ship=0, dc_ship=1):
    hits = 0
    for r_asteroid, c_asteroid, dr_asteroid, dc_asteroid in asteroids:
        # dr + t * ddr = 0   =>   t * ddr = -dr   =>   t = -dr // ddr
        dr = r_asteroid - r_ship
        ddr = dr_asteroid - dr_ship
        if ddr == 0 and dr != 0:
            continue
        if dr % ddr != 0:
            continue
        tr = -dr // ddr

        dc = c_asteroid - c_ship
        ddc = dc_asteroid - dc_ship
        if ddc == 0 and dc != 0:
            continue
        if dc % ddc != 0:
            continue
        tc = -dc // ddc

        if tr > 0 and tr == tc:
            hits += 1

    return hits


def solve2(asteroids):
    return min(solve1(asteroids, r, 0) for r in range(-10, 11))


# ********************************* part 1
time_start = time()
INPUT_FILE = "./data/m06.txt"
data = [line.rstrip('\n') for line in open(INPUT_FILE, "r")]

ans1 = solve1(parse(data))

print(f"part 1: {ans1}  ({time() - time_start:.3f}s)")

# ********************************* part 2
time_start = time()

ans2 = solve2(parse(data))

print(f"part 2: {ans2}  ({time() - time_start:.3f}s)")
