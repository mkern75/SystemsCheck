from time import time
from collections import Counter
from math import prod


def parse(data):
    messages = []
    for line in data:
        p = line.split("|")
        messages.append((p[0], p[1], p[2]))
    return messages


def solve(messages):
    res1 = 0
    cnt = Counter()
    for message in messages:
        cs1 = 0
        for char in message[0] + message[1]:
            cs1 ^= ord(char)
        cs2 = int(message[2])
        if cs1 != cs2:
            res1 += cs2
            for i in range(0, len(message[1]), 2):
                cnt[message[1][i:i + 2]] += 1
    res2 = prod(x[1] for x in cnt.most_common(2))
    return res1, res2


# ********************************* part 1 + 2
time_start = time()
INPUT_FILE = "./data/m04.txt"
data = [line.rstrip('\n') for line in open(INPUT_FILE, "r")]

ans1, ans2 = solve(parse(data))

print(f"part 1: {ans1}")
print(f"part 2: {ans2}  ({time() - time_start:.3f}s)")
