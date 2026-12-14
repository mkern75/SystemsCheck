from time import time
import re
from collections import Counter


def parse(data):
    state = []
    for line in data[0].split(";"):
        p = line.split("->")
        state.append((*map(int, re.findall(r"-?\d+", p[0])), p[1]))
    return frozenset(state)


def next_period(state_init, mod=360):
    state = []
    seen = set()
    cnt = Counter()
    for x, y, s in state_init:
        seen.add((x, y))
        if s == "active":
            state.append((x, y, "fading"))
            for dx in range(-2, 3):
                for dy in range(-2, 3):
                    cnt[(x + dx) % mod, (y + dy) % mod] += 1
        elif s == "fading":
            state.append((x, y, "dormant"))
        elif s == "dormant":
            pass
    for (x, y), c in cnt.items():
        if c >= 3 and (x, y) not in seen:
            state.append((x, y, "active"))
    return frozenset(state)


# ********************************* part 1
time_start = time()
INPUT_FILE = "./data/m15.txt"
data = [line.rstrip('\n') for line in open(INPUT_FILE, "r")]

state = parse(data)
for _ in range(10):
    state = next_period(state, 360)

ans1 = sum(1 for _, _, s in state if s in ["active", "fading"])
print(f"part 1: {ans1}  ({time() - time_start:.3f}s)")

# ********************************* part 2
time_start = time()

target = 1_000_000_000
t = 0
state = parse(data)
mem = {state: t}

while t < target:
    t += 1
    state = next_period(state, 360)
    if state not in mem:
        mem[state] = t
    else:
        p = t - mem[state]
        t += (target - t) // p * p  # jump forward in time

ans2 = sum(1 for _, _, s in state if s in ["active", "fading"])
print(f"part 2: {ans2}  ({time() - time_start:.3f}s)")
