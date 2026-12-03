import re
import time
from pathlib import Path


REFERENCE = {
    "children": 3,
    "cats": 7,
    "samoyeds": 2,
    "pomeranians": 3,
    "akitas": 0,
    "vizslas": 0,
    "goldfish": 5,
    "trees": 3,
    "cars": 2,
    "perfumes": 1,
}


def find_sue(text: str) -> int:
    for line in text.splitlines():
        match = re.fullmatch(r"Sue (\d+): (.+)", line)
        if match is None:
            raise ValueError(f"Invalid Sue line: {line!r}")
        sue_id, properties = match.groups()
        details = dict(re.findall(r"(\w+): (\d+)", properties))
        if all(REFERENCE[name] == int(value) for name, value in details.items()):
            return int(sue_id)
    raise ValueError("No Sue matches the reference")


def main() -> None:
    text = Path(__file__).with_name("day16.txt").read_text().rstrip("\r\n")
    start = time.perf_counter()
    answer = find_sue(text)
    print(f"{answer} ({(time.perf_counter() - start) * 1000:.2f} ms)")


if __name__ == "__main__":
    main()
