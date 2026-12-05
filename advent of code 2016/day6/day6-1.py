from collections import Counter
from pathlib import Path
import time

data = Path(__file__).with_name("day6.txt").read_text().rstrip("\r\n")
columns = list(zip(*data.splitlines()))
t0 = time.perf_counter()
ans = "".join(Counter(column).most_common(1)[0][0] for column in columns)
print(f"{ans} ({(time.perf_counter() - t0) * 1000:.2f} ms)")
