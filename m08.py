from time import time

INF = 1 << 31


def parse(blocks):
    parent = {}
    s1 = set()
    for line in blocks[0]:
        i1 = line.index("-")
        i2 = line.index(">")
        u = line[:i1]
        v = line[i2 + 1:]
        w = int(line[i1 + 2:i2 - 1])
        parent[u] = (v, w)
        s1.add(v)
    rubbish = {}
    for line in blocks[1]:
        p = line.split()
        rubbish[p[0]] = int(p[1])
    return parent, rubbish.keys() - s1, rubbish


def solve1(parent, chutes, rubbish):
    res = INF
    for chute in chutes:
        curr, dist = chute, 0
        while curr != "inc":
            curr, w = parent[curr]
            dist += w
        res = min(res, dist)
    return res


def solve2(parent, chutes, rubbish):
    res = INF
    curr = [(chute, 0) for chute in chutes]
    while curr:
        curr_next = []
        to_clear = set()
        t_min = min(t for _, t in curr)
        for v, t in curr:
            if t == t_min:
                u, w = parent[v]
                if u == "inc":
                    res = min(res, t + w + rubbish[v])
                else:
                    curr_next.append((u, t + w + rubbish[v]))
                to_clear.add(v)
            else:
                curr_next.append((v, t))
        curr = curr_next
        for v in to_clear:
            rubbish[v] = 0
    return res


# ********************************* part 1
time_start = time()
INPUT_FILE = "./data/m08.txt"
blocks = [block.splitlines() for block in open(INPUT_FILE, "r").read().split("\n\n")]

ans1 = solve1(*parse(blocks))

print(f"part 1: {ans1}  ({time() - time_start:.3f}s)")

# ********************************* part 2
time_start = time()

ans2 = solve2(*parse(blocks))

print(f"part 2: {ans2}  ({time() - time_start:.3f}s)")
