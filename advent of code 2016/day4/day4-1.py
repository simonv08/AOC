from collections import Counter
from pathlib import Path
import re
import time

data = Path(__file__).with_name("day4.txt").read_text().rstrip("\r\n")
rooms = [re.fullmatch(r"([a-z-]+)-(\d+)\[([a-z]+)\]", line).groups()
         for line in data.splitlines()]
t0 = time.perf_counter()
ans = 0
for name, sector, checksum in rooms:
    expected = "".join(sorted(Counter(name.replace("-", "")).items(),
                              key=lambda item: (-item[1], item[0]))[i][0]
                       for i in range(5))
    if expected == checksum:
        ans += int(sector)
print(f"{ans} ({(time.perf_counter() - t0) * 1000:.2f} ms)")
