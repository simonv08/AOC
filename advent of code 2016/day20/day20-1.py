from pathlib import Path
import re
import time

data = Path(__file__).with_name("day20.txt").read_text().rstrip("\r\n")
ranges = sorted(tuple(map(int, re.findall(r"\d+", line))) for line in data.splitlines())
t0 = time.perf_counter()
candidate = 0
for low, high in ranges:
    if low > candidate:
        break
    candidate = max(candidate, high + 1)
ans = candidate
print(f"{ans} ({(time.perf_counter() - t0) * 1000:.2f} ms)")
