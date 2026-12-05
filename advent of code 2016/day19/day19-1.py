from pathlib import Path
import time

n = int(Path(__file__).with_name("day19.txt").read_text().strip())
t0 = time.perf_counter()
power = 1 << (n.bit_length() - 1)
ans = 2 * (n - power) + 1
print(f"{ans} ({(time.perf_counter() - t0) * 1000:.2f} ms)")
