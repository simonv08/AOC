from math import lcm
from pathlib import Path
import re
import time

data = Path(__file__).with_name("day15.txt").read_text().rstrip("\r\n")
discs = [(int(size), int(position)) for size, position
         in re.findall(r"has (\d+) positions; at time=0, it is at position (\d+)", data)]
discs.append((11, 0))
t0 = time.perf_counter()
ans = 0
step = 1
for number, (size, position) in enumerate(discs, 1):
    while (position + ans + number) % size:
        ans += step
    step = lcm(step, size)
print(f"{ans} ({(time.perf_counter() - t0) * 1000:.2f} ms)")
