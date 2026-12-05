from pathlib import Path
import re
import time

data = Path(__file__).with_name("day5.txt").read_text().rstrip("\r\n")
buttons = re.findall(r"\[([^\]]+)\]", data)


def press(value, button):
    if button.isdigit():
        return int(str(value) + button) if value else int(button)
    if button.startswith("*"):
        return value * int(button[1:])
    if button.startswith("/"):
        return value // int(button[1:])
    if "->" in button:
        old, new = button.split("->")
        return int(str(value).replace(old, new))
    if button == "oct":
        return int(format(value, "o"))
    if button == "bksp":
        return value // 10
    raise ValueError(f"Unknown button: {button}")


def reachable_sum(available_buttons, limit=9999):
    reached = {0}
    frontier = [0]
    while frontier:
        next_frontier = []
        for value in frontier:
            for button in available_buttons:
                result = press(value, button)
                if result > limit:
                    result = value
                if result not in reached:
                    reached.add(result)
                    next_frontier.append(result)
        frontier = next_frontier
    return sum(reached)


t0 = time.perf_counter()
ans = reachable_sum(buttons)
print(f"{ans} ({(time.perf_counter() - t0) * 1000:.2f} ms)")