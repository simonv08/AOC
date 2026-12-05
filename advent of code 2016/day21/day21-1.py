from pathlib import Path
import re
import time

data = Path(__file__).with_name("day21.txt").read_text().rstrip("\r\n")
instructions = data.splitlines()
t0 = time.perf_counter()
password = list("abcdefgh")
for line in instructions:
    if match := re.fullmatch(r"swap position (\d+) with position (\d+)", line):
        x, y = map(int, match.groups())
        password[x], password[y] = password[y], password[x]
    elif match := re.fullmatch(r"swap letter (.) with letter (.)", line):
        x, y = match.groups()
        password = [y if ch == x else x if ch == y else ch for ch in password]
    elif match := re.fullmatch(r"rotate (left|right) (\d+) steps?", line):
        direction, amount = match.groups()
        amount = int(amount) % len(password)
        if direction == "left":
            amount = -amount
        password = password[-amount:] + password[:-amount] if amount else password
    elif match := re.fullmatch(r"rotate based on position of letter (.)", line):
        index = password.index(match[1])
        amount = 1 + index + (index >= 4)
        amount %= len(password)
        password = password[-amount:] + password[:-amount]
    elif match := re.fullmatch(r"reverse positions (\d+) through (\d+)", line):
        x, y = map(int, match.groups())
        password[x:y + 1] = reversed(password[x:y + 1])
    elif match := re.fullmatch(r"move position (\d+) to position (\d+)", line):
        x, y = map(int, match.groups())
        password.insert(y, password.pop(x))
    else:
        x, y = map(int, re.findall(r"\d+", line))
        password[x], password[y] = password[y], password[x]
ans = "".join(password)
print(f"{ans} ({(time.perf_counter() - t0) * 1000:.2f} ms)")
