from collections import defaultdict, deque
from pathlib import Path
import re
import time

data = Path(__file__).with_name("day10.txt").read_text().rstrip("\r\n")
values = [(int(v), int(b)) for v, b in re.findall(r"value (\d+) goes to bot (\d+)", data)]
rules = {int(bot): (low_type, int(low), high_type, int(high))
         for bot, low_type, low, high_type, high
         in re.findall(r"bot (\d+) gives low to (bot|output) (\d+) and high to (bot|output) (\d+)", data)}
t0 = time.perf_counter()
bots = defaultdict(list)
outputs = defaultdict(list)
queue = deque()
for value, bot in values:
    bots[bot].append(value)
    if len(bots[bot]) == 2:
        queue.append(bot)
while queue:
    bot = queue.popleft()
    low, high = sorted(bots[bot])
    low_type, low_target, high_type, high_target = rules[bot]
    for kind, target, value in ((low_type, low_target, low), (high_type, high_target, high)):
        if kind == "bot":
            bots[target].append(value)
            if len(bots[target]) == 2:
                queue.append(target)
        else:
            outputs[target].append(value)
    bots[bot].clear()
ans = outputs[0][0] * outputs[1][0] * outputs[2][0]
print(f"{ans} ({(time.perf_counter() - t0) * 1000:.2f} ms)")
