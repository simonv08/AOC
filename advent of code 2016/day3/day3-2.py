from pathlib import Path
import re
import time

data = Path(__file__).with_name("day3.txt").read_text().rstrip("\r\n")
rows = [list(map(int, re.findall(r"\d+", line))) for line in data.splitlines()]
t0 = time.perf_counter()
triangles = [rows[r + i][c] for r in range(0, len(rows), 3) for c in range(3) for i in range(3)]
ans = sum(a + b > c and a + c > b and b + c > a
          for a, b, c in zip(triangles[::3], triangles[1::3], triangles[2::3]))
print(f"{ans} ({(time.perf_counter() - t0) * 1000:.2f} ms)")
