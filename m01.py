from time import time
from collections import defaultdict


def solve1(data):
    events_by_id = defaultdict(list)
    for line in data:
        p = line.split()
        t = int(p[0][2:])
        id = int(p[1][1:])
        event = p[2]
        events_by_id[id].append((t, event))

    res = 0
    for events_list in events_by_id.values():
        events_list.sort()
        for i in range(len(events_list) - 1):
            if events_list[i][1] == "disabled" and events_list[i + 1][1] == "enabled":
                res = max(res, events_list[i + 1][0] - events_list[i][0])
    return res


def solve2(data):
    events_by_time = defaultdict(list)
    for line in data:
        p = line.split()
        t = int(p[0][2:])
        id = int(p[1][1:])
        event = p[2]
        events_by_time[t].append((id, event))

    disabled = set()
    timeline = [(0, 0)]
    for t in sorted(events_by_time.keys()):
        for id, event in events_by_time[t]:
            if event == "disabled":
                disabled.add(id)
            else:
                disabled.discard(id)
        if len(disabled) != timeline[-1][1]:
            timeline.append((t, len(disabled)))

    res_max_duration = 0
    res_n_disabled = 0
    for i in range(len(timeline) - 1):
        if timeline[i][1] > res_n_disabled:
            res_n_disabled = timeline[i][1]
            res_max_duration = timeline[i + 1][0] - timeline[i][0]
        elif timeline[i][1] == res_n_disabled:
            res_max_duration = max(res_max_duration, timeline[i + 1][0] - timeline[i][0])
    return res_max_duration


# ********************************* part 1
time_start = time()
INPUT_FILE = "./data/m01.txt"
data = [line.rstrip('\n') for line in open(INPUT_FILE, "r")]

ans1 = solve1(data)

print(f"part 1: {ans1}  ({time() - time_start:.3f}s)")

# ********************************* part 2
time_start = time()

ans2 = solve2(data)

print(f"part 2: {ans2}  ({time() - time_start:.3f}s)")
