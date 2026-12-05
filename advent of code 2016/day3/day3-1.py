from pathlib import Path
import re
import time

data = Path(__file__).with_name("day3.txt").read_text().rstrip("\r\n")
triangles = [list(map(int, re.findall(r"\d+", line))) for line in data.splitlines()]
t0 = time.perf_counter()
ans = sum(a + b > c and a + c > b and b + c > a for a, b, c in triangles)
print(f"{ans} ({(time.perf_counter() - t0) * 1000:.2f} ms)")
