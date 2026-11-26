from time import time
import re
from collections import defaultdict, Counter
from heapq import heappush, heappop


def manhattan(x1: int, y1: int, x2: int = 0, y2: int = 0) -> int:
    return abs(x1 - x2) + abs(y1 - y2)


class ProductionSimulation1:

    def __init__(self, data_blocks):
        self.n_jobs = len(data_blocks)
        self.jobs = defaultdict(list)
        for i in range(self.n_jobs):
            job_id = int(blocks[i][0][1:])
            for line in blocks[i][1:]:
                self.jobs[job_id].append(tuple(map(int, re.findall(r"-?\d+", line))))
        self.t = 0

    def run(self):
        for job in self.jobs.keys():
            x_part, y_part = 0, 0
            x_machine, y_machine = 0, 0
            for _, machine, tool, duration in self.jobs[job]:
                y_machine, x_machine = divmod(machine, 5)
                self.t += max(manhattan(x_part, y_part, x_machine, y_machine),
                              manhattan(0, 0, x_machine, y_machine))
                self.t += duration
                x_part, y_part = x_machine, y_machine
            self.t += manhattan(x_machine, y_machine, 0, 0)
        return self.t


class ProductionSimulation2:
    READY = 0
    BUSY = 1
    COMPLETED = 2

    def __init__(self, data_blocks, debug=False):
        self.n_jobs = len(data_blocks)
        self.jobs = defaultdict(list)
        for i in range(self.n_jobs):
            job_id = int(blocks[i][0][1:])
            for line in blocks[i][1:]:
                self.jobs[job_id].append(tuple(map(int, re.findall(r"-?\d+", line))))
        self.debug = debug
        
        self.time = 0
        self.time_queue = [self.time]
        self.ops_cnt = Counter()
        self.job_status = defaultdict(lambda: ProductionSimulation2.READY)
        self.machine_status = defaultdict(lambda: ProductionSimulation2.READY)
        self.tool_status = defaultdict(lambda: ProductionSimulation2.READY)
        self.part_status = defaultdict(lambda: ProductionSimulation2.READY)
        self.part_location = defaultdict(lambda: (0, 0))
        self.event_job_ready = defaultdict(list)
        self.event_machine_ready = defaultdict(list)
        self.event_tool_ready = defaultdict(list)
        self.event_part_ready = defaultdict(list)

    def more_to_do(self):
        return len(self.time_queue) > 0

    def next_time(self):
        self.time = heappop(self.time_queue)
        while self.time_queue and self.time_queue[0] == self.time:
            heappop(self.time_queue)
        if self.debug:
            print(f"time={self.time}")

    def check_job_readiness(self):
        for job in self.event_job_ready[self.time]:
            self.ops_cnt[job] += 1
            if self.ops_cnt[job] < len(self.jobs[job]):
                self.job_status[job] = ProductionSimulation2.READY
                if self.debug:
                    print(f"  job {job} is again available")
            else:
                self.job_status[job] = ProductionSimulation2.COMPLETED
                if self.debug:
                    print(f"  job {job} is completed")

    def check_machine_readiness(self):
        for machine in self.event_machine_ready[self.time]:
            self.machine_status[machine] = ProductionSimulation2.READY
            if self.debug:
                print(f"  machine {machine} is once more ready")

    def check_tool_readiness(self):
        for tool in self.event_tool_ready[self.time]:
            self.tool_status[tool] = ProductionSimulation2.READY
            if self.debug:
                print(f"  tool {tool} is once more ready")

    def check_part_readiness(self):
        for part, x, y in self.event_part_ready[self.time]:
            self.part_status[part] = ProductionSimulation2.READY
            self.part_location[part] = (x, y)
            if self.debug:
                print(f"  part {part} is once more ready at location {x}/{y}")

    def start_ops(self):
        for job in self.jobs.keys():
            if self.job_status[job] != ProductionSimulation2.READY:
                continue
            if self.part_status[job] != ProductionSimulation2.READY:
                continue
            op, machine, tool, duration = self.jobs[job][self.ops_cnt[job]]
            if self.machine_status[machine] != ProductionSimulation2.READY:
                continue
            if self.tool_status[tool] != ProductionSimulation2.READY:
                continue
            y_machine, x_machine = divmod(machine, 5)  # machine location
            t1 = manhattan(x_machine, y_machine)  # tool to machine
            t2 = manhattan(x_machine, y_machine, *self.part_location[job])  # part to machine
            self.job_status[job] = ProductionSimulation2.BUSY
            self.event_job_ready[self.time + max(t1, t2) + duration].append(job)
            self.machine_status[machine] = ProductionSimulation2.BUSY
            self.event_machine_ready[self.time + max(t1, t2) + duration].append(machine)
            self.tool_status[tool] = ProductionSimulation2.BUSY
            self.event_tool_ready[self.time + max(t1, t2) + duration + t1].append(tool)
            self.part_status[job] = ProductionSimulation2.BUSY
            self.event_part_ready[self.time + max(t1, t2) + duration].append((job, x_machine, y_machine))
            heappush(self.time_queue, self.time + max(t1, t2) + duration)
            heappush(self.time_queue, self.time + max(t1, t2) + duration + t1)
            if self.debug:
                print(f"  job {job}, op {op} started on machine {machine} with tool {tool}")

    def move_parts_back_to_base(self):
        for part in self.jobs.keys():
            if self.part_status[part] == ProductionSimulation2.READY:
                if self.part_location[part] == (0, 0):
                    continue
                t1 = manhattan(*self.part_location[part])
                self.part_status[part] = ProductionSimulation2.BUSY
                self.event_part_ready[self.time + t1].append((part, 0, 0))
                heappush(self.time_queue, self.time + t1)
                if self.debug:
                    print(f"  part {part} is moving back to staging")

    def run(self):
        while self.more_to_do():
            self.next_time()
            self.check_job_readiness()
            self.check_machine_readiness()
            self.check_tool_readiness()
            self.check_part_readiness()
            self.start_ops()
            self.move_parts_back_to_base()
        return self.time


# ********************************* part 1
time_start = time()
INPUT_FILE = "./data/m10.txt"
blocks = [block.splitlines() for block in open(INPUT_FILE, "r").read().split("\n\n")]

sim1 = ProductionSimulation1(blocks)
ans1 = sim1.run()

print(f"part 1: {ans1}  ({time() - time_start:.3f}s)")

# ********************************* part 2
time_start = time()

sim2 = ProductionSimulation2(blocks)
ans2 = sim2.run()

print(f"part 2: {ans2}  ({time() - time_start:.3f}s)")
