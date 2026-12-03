import re
import time
from functools import cache
from pathlib import Path


def parse_preferences(text: str) -> dict[tuple[str, str], int]:
    preferences = {}
    for line in text.splitlines():
        match = re.fullmatch(
            r"(\w+) would (gain|lose) (\d+) happiness units by sitting next to (\w+)\.",
            line,
        )
        if match is None:
            raise ValueError(f"Invalid preference line: {line!r}")
        person, direction, amount, neighbor = match.groups()
        preferences[person, neighbor] = int(amount) * (1 if direction == "gain" else -1)
    return preferences


def maximum_happiness(preferences: dict[tuple[str, str], int]) -> int:
    people = sorted({person for pair in preferences for person in pair})
    if not people:
        raise ValueError("Input must contain at least one person")
    me = "__me__"
    for person in people:
        preferences[me, person] = preferences[person, me] = 0
    people.append(me)
    first = people[0]

    @cache
    def best(last: str, remaining: frozenset[str]) -> int:
        if not remaining:
            return preferences[last, first] + preferences[first, last]
        return max(
            preferences[last, person]
            + preferences[person, last]
            + best(person, remaining - {person})
            for person in remaining
        )

    return best(first, frozenset(people[1:]))


def main() -> None:
    text = Path(__file__).with_name("day13.txt").read_text().rstrip("\r\n")
    preferences = parse_preferences(text)

    start = time.perf_counter()
    answer = maximum_happiness(preferences)
    print(f"{answer} ({(time.perf_counter() - start) * 1000:.2f} ms)")


if __name__ == "__main__":
    main()
