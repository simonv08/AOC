from pathlib import Path
import time

data = Path(__file__).with_name("day2.txt").read_text().rstrip("\r\n")
instructions = data.splitlines()
t0 = time.perf_counter()
keypad = {(r, c): str(r * 3 + c + 1) for r in range(3) for c in range(3)}
r = c = 1
code = []
for line in instructions:
    for move in line:
        dr, dc = {"U": (-1, 0), "D": (1, 0), "L": (0, -1), "R": (0, 1)}[move]
        r, c = max(0, min(2, r + dr)), max(0, min(2, c + dc))
    code.append(keypad[r, c])
ans = "".join(code)
print(f"{ans} ({(time.perf_counter() - t0) * 1000:.2f} ms)")