from collections import deque
from pathlib import Path
import re
import time

data = Path(__file__).with_name("day22.txt").read_text().rstrip("\r\n")
nodes = {}
for x, y, size, used in re.findall(
    r"node-x(\d+)-y(\d+)\s+(\d+)T\s+(\d+)T", data
):
    nodes[int(x), int(y)] = (int(size), int(used))
t0 = time.perf_counter()
min_size = min(size for size, _ in nodes.values())
walls = {pos for pos, (_, used) in nodes.items() if used > min_size}
empty = next(pos for pos, (_, used) in nodes.items() if used == 0)
goal = (max(x for x, _ in nodes), 0)
queue = deque([(empty, goal, 0)])
seen = {(empty, goal)}
while queue:
    empty, goal, steps = queue.popleft()
    if goal == (0, 0):
        ans = steps
        break
    x, y = empty
    for neighbor in ((x + 1, y), (x - 1, y), (x, y + 1), (x, y - 1)):
        if neighbor not in nodes or neighbor in walls:
            continue
        next_goal = empty if neighbor == goal else goal
        state = (neighbor, next_goal)
        if state not in seen:
            seen.add(state)
            queue.append((neighbor, next_goal, steps + 1))
print(f"{ans} ({(time.perf_counter() - t0) * 1000:.2f} ms)")
