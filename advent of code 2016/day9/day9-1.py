from pathlib import Path
import re
import time

data = Path(__file__).with_name("day9.txt").read_text().rstrip("\r\n")
t0 = time.perf_counter()
ans = 0
i = 0
while i < len(data):
    if data[i] != "(":
        ans += 1
        i += 1
        continue
    match = re.match(r"\((\d+)x(\d+)\)", data[i:])
    length, repeats = map(int, match.groups())
    i += match.end() + length
    ans += length * repeats
print(f"{ans} ({(time.perf_counter() - t0) * 1000:.2f} ms)")
