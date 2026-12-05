from pathlib import Path
import re
import time

data = Path(__file__).with_name("day9.txt").read_text().rstrip("\r\n")
t0 = time.perf_counter()

def length_of(text):
    total = 0
    i = 0
    while i < len(text):
        if text[i] != "(":
            total += 1
            i += 1
            continue
        match = re.match(r"\((\d+)x(\d+)\)", text[i:])
        size, repeats = map(int, match.groups())
        start = i + match.end()
        total += repeats * length_of(text[start:start + size])
        i = start + size
    return total

ans = length_of(data)
print(f"{ans} ({(time.perf_counter() - t0) * 1000:.2f} ms)")
