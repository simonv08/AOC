from pathlib import Path
import time

data = Path(__file__).with_name("day2.txt").read_text().rstrip("\r\n")
instructions = data.splitlines()
keypad = {(0, 2): "1", (1, 1): "2", (1, 2): "3", (1, 3): "4",
          (2, 0): "5", (2, 1): "6", (2, 2): "7", (2, 3): "8", (2, 4): "9",
          (3, 1): "A", (3, 2): "B", (3, 3): "C", (4, 2): "D"}
t0 = time.perf_counter()
r, c = 2, 0
code = []
for line in instructions:
    for move in line:
        dr, dc = {"U": (-1, 0), "D": (1, 0), "L": (0, -1), "R": (0, 1)}[move]
        if (r + dr, c + dc) in keypad:
            r, c = r + dr, c + dc
    code.append(keypad[r, c])
ans = "".join(code)
print(f"{ans} ({(time.perf_counter() - t0) * 1000:.2f} ms)")