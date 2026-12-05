from pathlib import Path
import re
import time

data = Path(__file__).with_name("day22.txt").read_text().rstrip("\r\n")
nodes = [tuple(map(int, match)) for match in
         re.findall(r"node-x\d+-y\d+\s+(\d+)T\s+(\d+)T", data)]
t0 = time.perf_counter()
ans = sum(a_used > 0 and a_used <= b_size - b_used
          for i, (a_size, a_used) in enumerate(nodes)
          for j, (b_size, b_used) in enumerate(nodes) if i != j)
print(f"{ans} ({(time.perf_counter() - t0) * 1000:.2f} ms)")
