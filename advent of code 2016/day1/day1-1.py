from pathlib import Path
import time

data = Path(__file__).with_name("day1.txt").read_text().rstrip("\r\n")
steps = [part.strip() for part in data.split(",")]
t0 = time.perf_counter()
x = y = 0
direction = 0
for step in steps:
    direction = (direction + (1 if step[0] == "R" else -1)) % 4
    distance = int(step[1:])
    dx, dy = ((0, 1), (1, 0), (0, -1), (-1, 0))[direction]
    x += dx * distance
    y += dy * distance
ans = abs(x) + abs(y)
print(f"{ans} ({(time.perf_counter() - t0) * 1000:.2f} ms)")
