import re
import time
from pathlib import Path


def parse_input(text: str) -> tuple[list[tuple[str, str]], str]:
    sections = text.strip().split("\n\n")
    if len(sections) != 2:
        raise ValueError("Input must contain replacement rules and a molecule")
    rules = []
    for line in sections[0].splitlines():
        match = re.fullmatch(r"(\w+) => (\w+)", line)
        if match is None:
            raise ValueError(f"Invalid replacement rule: {line!r}")
        rules.append(match.groups())
    return rules, sections[1].strip()


def distinct_molecules(rules: list[tuple[str, str]], molecule: str) -> int:
    results = set()
    for source, replacement in rules:
        start = 0
        while (index := molecule.find(source, start)) != -1:
            results.add(molecule[:index] + replacement + molecule[index + len(source) :])
            start = index + 1
    return len(results)


def main() -> None:
    text = Path(__file__).with_name("day19.txt").read_text().rstrip("\r\n")
    rules, molecule = parse_input(text)

    start = time.perf_counter()
    answer = distinct_molecules(rules, molecule)
    print(f"{answer} ({(time.perf_counter() - start) * 1000:.2f} ms)")


if __name__ == "__main__":
    main()
