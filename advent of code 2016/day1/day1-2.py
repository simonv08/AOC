from pathlib import Path
import time

data = Path(__file__).with_name("day1.txt").read_text().rstrip("\r\n")
steps = [part.strip() for part in data.split(",")]
t0 = time.perf_counter()
x = y = 0
direction = 0
visited = {(0, 0)}
ans = None
for step in steps:
    direction = (direction + (1 if step[0] == "R" else -1)) % 4
    dx, dy = ((0, 1), (1, 0), (0, -1), (-1, 0))[direction]
    for _ in range(int(step[1:])):
        x += dx
        y += dy
        if (x, y) in visited:
            ans = abs(x) + abs(y)
            break
        visited.add((x, y))
    if ans is not None:
        break
print(f"{ans} ({(time.perf_counter() - t0) * 1000:.2f} ms)")
