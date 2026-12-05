from pathlib import Path
import time

n = int(Path(__file__).with_name("day19.txt").read_text().strip())
t0 = time.perf_counter()
power = 1
while power * 3 <= n:
    power *= 3
if n == power:
    ans = n
elif n <= 2 * power:
    ans = n - power
else:
    ans = 2 * n - 3 * power
print(f"{ans} ({(time.perf_counter() - t0) * 1000:.2f} ms)")
