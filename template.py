from time import time
import re
from collections import defaultdict, Counter


def nums(s: str) -> list[int]:
    return list(map(int, re.findall(r"-?\d+", s)))


# ********************************* part 1
time_start = time()
# INPUT_FILE = "./data/m0x.txt"
INPUT_FILE = "./data/m0x_test.txt"
data = [line.rstrip('\n') for line in open(INPUT_FILE, "r")]
# blocks = [block.splitlines() for block in open(INPUT_FILE, "r").read().split("\n\n")]

ans1 = 0

print(f"part 1: {ans1}  ({time() - time_start:.3f}s)")

# ********************************* part 2
time_start = time()

ans2 = 0

print(f"part 2: {ans2}  ({time() - time_start:.3f}s)")
