from time import time

FF = int("FF", 16)
FE = int("FE", 16)


def parse(data):
    return [int(s, 16) for s in data[0].split()]


def solve(bytes, ignore_fe=True):
    n = len(bytes)
    ps = [0] * (n + 1)
    i = 0
    while i < n:
        if bytes[i] == FF:
            ps[i + 3] = ps[i + 2] = ps[i + 1] = ps[i] + bytes[i + 2]
            i += 3
        elif bytes[i] == FE and not ignore_fe:
            l = i - bytes[i + 1]
            r = l + bytes[i + 2]
            ps[i + 3] = ps[i + 2] = ps[i + 1] = ps[i] + ps[r] - ps[l]
            i += 3
        else:
            ps[i + 1] = ps[i] + 1
            i += 1
    return ps[-1]


# ********************************* part 1
time_start = time()
INPUT_FILE = "./data/m11.txt"
data = [line.rstrip('\n') for line in open(INPUT_FILE, "r")]

ans1 = solve(parse(data))

print(f"part 1: {ans1}  ({time() - time_start:.3f}s)")

# ********************************* part 2
time_start = time()

ans2 = solve(parse(data), False)

print(f"part 2: {ans2}  ({time() - time_start:.3f}s)")
