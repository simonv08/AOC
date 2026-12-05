from collections import deque
from pathlib import Path
import re
import time

data = Path(__file__).with_name("day11.txt").read_text().rstrip("\r\n")
items = {}
for floor, line in enumerate(data.splitlines()):
    for element, kind in re.findall(r"(\w+)(?:-compatible)? (microchip|generator)", line):
        items.setdefault(element, [None, None])[0 if kind == "generator" else 1] = floor
items.update({"elerium": [0, 0], "dilithium": [0, 0]})
start = (0, tuple(sorted(map(tuple, items.values()))))

def safe(pairs):
    generators = {g for g, _ in pairs}
    return all(c == g or c not in generators for g, c in pairs)

t0 = time.perf_counter()
queue = deque([(start, 0)])
seen = {start}
ans = None
while queue:
    (elevator, pairs), steps = queue.popleft()
    if all(g == 3 and c == 3 for g, c in pairs):
        ans = steps
        break
    on_floor = [(i, k) for i, pair in enumerate(pairs) for k, floor in enumerate(pair)
                if floor == elevator]
    loads = [(item,) for item in on_floor] + [
        (on_floor[i], on_floor[j]) for i in range(len(on_floor)) for j in range(i + 1, len(on_floor))
    ]
    for direction in (1, -1):
        destination = elevator + direction
        if not 0 <= destination <= 3:
            continue
        if direction < 0 and not any(floor < elevator for pair in pairs for floor in pair):
            continue
        for load in loads:
            updated = [list(pair) for pair in pairs]
            for i, kind in load:
                updated[i][kind] = destination
            updated = tuple(sorted(map(tuple, updated)))
            state = (destination, updated)
            if state not in seen and safe(updated):
                seen.add(state)
                queue.append((state, steps + 1))
print(f"{ans} ({(time.perf_counter() - t0) * 1000:.2f} ms)")
