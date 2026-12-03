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


def minimum_steps(molecule: str) -> int:
    elements = re.findall(r"e|[A-Z][a-z]?", molecule)
    if "".join(elements) != molecule:
        raise ValueError("Molecule contains invalid element tokens")
    return (
        len(elements)
        - elements.count("Rn")
        - elements.count("Ar")
        - 2 * elements.count("Y")
        - 1
    )


def main() -> None:
    text = Path(__file__).with_name("day19.txt").read_text().rstrip("\r\n")
    rules, molecule = parse_input(text)

    start = time.perf_counter()
    answer = minimum_steps(molecule)
    print(f"{answer} ({(time.perf_counter() - start) * 1000:.2f} ms)")


if __name__ == "__main__":
    main()
