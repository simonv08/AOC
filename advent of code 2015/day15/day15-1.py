import re
import time
from pathlib import Path


def parse_ingredients(text: str) -> list[tuple[int, ...]]:
    ingredients = []
    for line in text.splitlines():
        match = re.fullmatch(
            r"\w+: capacity (-?\d+), durability (-?\d+), flavor (-?\d+), texture (-?\d+), calories (-?\d+)",
            line,
        )
        if match is None:
            raise ValueError(f"Invalid ingredient line: {line!r}")
        ingredients.append(tuple(map(int, match.groups())))
    if not ingredients:
        raise ValueError("Input must contain at least one ingredient")
    return ingredients


def best_score(ingredients: list[tuple[int, ...]], calories: int | None = None) -> int:
    best = 0

    def search(index: int, remaining: int, totals: list[int]) -> None:
        nonlocal best
        if index == len(ingredients) - 1:
            quantities = [*totals, remaining]
            properties = [
                sum(quantity * ingredients[i][p] for i, quantity in enumerate(quantities))
                for p in range(5)
            ]
            if calories is None or properties[4] == calories:
                score = 1
                for value in properties[:4]:
                    score *= max(0, value)
                best = max(best, score)
            return

        for amount in range(remaining + 1):
            search(
                index + 1,
                remaining - amount,
                [*totals, amount],
            )

    search(0, 100, [])
    return best


def main() -> None:
    text = Path(__file__).with_name("day15.txt").read_text().rstrip("\r\n")
    ingredients = parse_ingredients(text)

    start = time.perf_counter()
    answer = best_score(ingredients)
    print(f"{answer} ({(time.perf_counter() - start) * 1000:.2f} ms)")


if __name__ == "__main__":
    main()
