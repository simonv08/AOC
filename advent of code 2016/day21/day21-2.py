from pathlib import Path
import re
import time

data = Path(__file__).with_name("day21.txt").read_text().rstrip("\r\n")
instructions = data.splitlines()
t0 = time.perf_counter()
password = list("fbgdceah")
for line in reversed(instructions):
    if match := re.fullmatch(r"swap position (\d+) with position (\d+)", line):
        x, y = map(int, match.groups())
        password[x], password[y] = password[y], password[x]
    elif match := re.fullmatch(r"swap letter (.) with letter (.)", line):
        x, y = match.groups()
        password = [y if ch == x else x if ch == y else ch for ch in password]
    elif match := re.fullmatch(r"rotate (left|right) (\d+) steps?", line):
        direction, amount = match.groups()
        amount = int(amount) % len(password)
        if direction == "right":
            amount = -amount
        password = password[-amount:] + password[:-amount] if amount else password
    elif match := re.fullmatch(r"rotate based on position of letter (.)", line):
        letter = match[1]
        current = password.index(letter)
        for amount in range(len(password)):
            candidate = password[amount:] + password[:amount]
            old = candidate.index(letter)
            if (old + 1 + old + (old >= 4)) % len(password) == current:
                password = candidate
                break
    elif match := re.fullmatch(r"reverse positions (\d+) through (\d+)", line):
        x, y = map(int, match.groups())
        password[x:y + 1] = reversed(password[x:y + 1])
    elif match := re.fullmatch(r"move position (\d+) to position (\d+)", line):
        x, y = map(int, match.groups())
        password.insert(x, password.pop(y))
    else:
        x, y = map(int, re.findall(r"\d+", line))
        password[x], password[y] = password[y], password[x]
ans = "".join(password)
print(f"{ans} ({(time.perf_counter() - t0) * 1000:.2f} ms)")
