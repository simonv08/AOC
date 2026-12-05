from pathlib import Path
import time

data = Path(__file__).with_name("day18.txt").read_text().strip()
t0 = time.perf_counter()
width = len(data)
mask = (1 << width) - 1
row = sum((ch == "^") << i for i, ch in enumerate(data))
ans = 0
for _ in range(400_000):
    ans += width - row.bit_count()
    row = ((row << 1) ^ (row >> 1)) & mask
print(f"{ans} ({(time.perf_counter() - t0) * 1000:.2f} ms)")
