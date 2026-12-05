from pathlib import Path
import re
import time

data = Path(__file__).with_name("day4.txt").read_text().rstrip("\r\n")
rooms = [re.fullmatch(r"([a-z-]+)-(\d+)\[([a-z]+)\]", line).groups()
         for line in data.splitlines()]
t0 = time.perf_counter()
ans = None
for name, sector, _ in rooms:
    shift = int(sector) % 26
    decrypted = "".join(" " if ch == "-" else chr((ord(ch) - 97 + shift) % 26 + 97)
                        for ch in name)
    if "northpole" in decrypted:
        ans = int(sector)
        break
print(f"{ans} ({(time.perf_counter() - t0) * 1000:.2f} ms)")
