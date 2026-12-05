from pathlib import Path
import re
import time

data = Path(__file__).with_name("day7.txt").read_text().rstrip("\r\n")
addresses = data.splitlines()
t0 = time.perf_counter()
ans = 0
for address in addresses:
    parts = re.split(r"[\[\]]", address)
    supernets, hypernets = parts[::2], parts[1::2]
    has_abba = lambda text: any(a == d and b == c and a != b
                                for a, b, c, d in zip(text, text[1:], text[2:], text[3:]))
    ans += has_abba(" ".join(supernets)) and not any(has_abba(part) for part in hypernets)
print(f"{ans} ({(time.perf_counter() - t0) * 1000:.2f} ms)")
