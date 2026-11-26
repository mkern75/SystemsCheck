from time import time
from collections import Counter


def parse(data):
    relays = []
    for line in data:
        p = line.split()
        id = p[0]
        power_in = int(p[1])
        power_out = int(p[2])
        loads = {id[-9:-6], id[-6:-3], id[-3:]}
        relays.append((id, power_in, power_out, loads))
    return relays


def solve1(relays):
    res = 0
    for _, power_in, power_out, _ in relays:
        efficiency = 100 * power_out // power_in
        if efficiency < 97:
            res += efficiency
    return res


def solve2(relays):
    cnt = Counter()
    for _, power_in, power_out, loads in relays:
        efficiency = 100 * power_out // power_in
        if efficiency < 97:
            for load in loads:
                cnt[load] += efficiency
    return cnt.most_common(1)[0][1]


# ********************************* part 1
time_start = time()
INPUT_FILE = "./data/m07.txt"
data = [line.rstrip('\n') for line in open(INPUT_FILE, "r")]

ans1 = solve1(parse(data))

print(f"part 1: {ans1}  ({time() - time_start:.3f}s)")

# ********************************* part 2
time_start = time()

ans2 = solve2((parse(data)))

print(f"part 2: {ans2}  ({time() - time_start:.3f}s)")