from pathlib import Path
import re
import time

data = Path(__file__).with_name("day8.txt").read_text().rstrip("\r\n")
instructions = data.splitlines()
t0 = time.perf_counter()
screen = [[False] * 50 for _ in range(6)]
for instruction in instructions:
    if match := re.fullmatch(r"rect (\d+)x(\d+)", instruction):
        width, height = map(int, match.groups())
        for r in range(height):
            for c in range(width):
                screen[r][c] = True
    elif match := re.fullmatch(r"rotate row y=(\d+) by (\d+)", instruction):
        row, amount = map(int, match.groups())
        shift = amount % 50
        screen[row] = screen[row][-shift:] + screen[row][:-shift] if shift else screen[row]
    else:
        column, amount = map(int, re.fullmatch(r"rotate column x=(\d+) by (\d+)", instruction).groups())
        values = [screen[r][column] for r in range(6)]
        shift = amount % 6
        values = values[-shift:] + values[:-shift] if shift else values
        for r, value in enumerate(values):
            screen[r][column] = value
ans = "\n" + "\n".join("".join("#" if pixel else " " for pixel in row) for row in screen)
print(f"{ans}\n({(time.perf_counter() - t0) * 1000:.2f} ms)")
