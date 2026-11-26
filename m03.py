from time import time
from collections import deque


class RelaySimulation:

    def __init__(self, data_blocks):
        self.n = len(data_blocks[0])
        self.start_idx = 0
        self.dest_idx = self.n - 1
        self.relays = [(0, 0) for _ in range(self.n)]  # type: list[tuple[int,int]]
        for line in data_blocks[0]:
            p = line.split()
            id = p[0][1:]
            x = int(p[1][1:])
            y = int(p[2][1:])
            if id == "S":
                self.relays[self.start_idx] = (x, y)
            elif id == "D":
                self.relays[self.dest_idx] = (x, y)
            else:
                self.relays[int(id)] = (x, y)
        self.message = list(map(int, data_blocks[1][0].split(",")))

        self.neighbours = [[] for _ in range(self.n)]
        for i in range(self.n - 1):
            for j in range(i + 1, self.n):
                if self._manhattan(i, j) <= 5:
                    self.neighbours[i].append(j)
                    self.neighbours[j].append(i)

        self.buffer = [deque() for _ in range(self.n)]
        self.seen = [set() for _ in range(self.n)]

    def _manhattan(self, i, j):
        return abs(self.relays[i][0] - self.relays[j][0]) + abs(self.relays[i][1] - self.relays[j][1])

    def calc_n_paths(self):
        res = 0
        todo = [(self.start_idx, {self.start_idx})]
        for curr, seen in todo:
            if curr == self.dest_idx:
                res += 1
            else:
                for nxt in self.neighbours[curr]:
                    if nxt not in seen:
                        todo.append((nxt, seen | {nxt}))
        return res

    def _transmit_to(self, relay_idx, chunk):
        if chunk in self.seen[relay_idx]:
            return False
        self.buffer[relay_idx].append(chunk)
        self.seen[relay_idx].add(chunk)
        return True

    def _next_trasnmitter(self):
        for i in range(self.n - 1):
            if not self.buffer[i]:
                continue
            for chunk in self.buffer[i]:
                for j in self.neighbours[i]:
                    if chunk not in self.seen[j]:
                        return i
        return -1

    def transmit_message(self):
        t = 0
        for chunk in self.message:
            self._transmit_to(self.start_idx, chunk)

        while True:
            curr = self._next_trasnmitter()
            if curr == -1:
                break
            t += 1

            nxt = list(self.neighbours[curr])
            nxt.sort(key=lambda i: (self._manhattan(curr, i), len(self.buffer[i]), i))
            m = len(nxt)

            i = 0
            k = len(self.buffer[curr])
            for _ in range(k):
                chunk = self.buffer[curr].popleft()
                for _ in range(m):
                    success = self._transmit_to(nxt[i], chunk)
                    i = (i + 1) % m
                    if success:
                        break
                else:
                    self.buffer[curr].append(chunk)

        res1 = len(self.buffer[self.dest_idx])
        res2 = 0
        for _ in range(min(5, len(self.buffer[self.dest_idx]))):
            res2 += self.buffer[self.dest_idx].pop()
        return res1 * res2


# ********************************* part 1
time_start = time()
INPUT_FILE = "./data/m03.txt"
blocks = [block.splitlines() for block in open(INPUT_FILE, "r").read().split("\n\n")]

sim = RelaySimulation(blocks)
ans1 = sim.calc_n_paths()

print(f"part 1: {ans1}  ({time() - time_start:.3f}s)")

# ********************************* part 2
time_start = time()

ans2 = sim.transmit_message()
print(f"part 2: {ans2}  ({time() - time_start:.3f}s)")
