from __future__ import annotations

from pathlib import Path


def encoded_length(literal: str) -> int:
	length = 2  # surrounding quotes
	for char in literal:
		if char in ("\\", '"'):
			length += 2
		else:
			length += 1
	return length


def solve(lines: list[str]) -> int:
	code_total = 0
	encoded_total = 0

	for line in lines:
		literal = line.strip()
		if not literal:
			continue
		code_total += len(literal)
		encoded_total += encoded_length(literal)

	return encoded_total - code_total


def main() -> None:
	input_path = Path(__file__).with_name("day8.txt")
	lines = input_path.read_text(encoding="utf-8").splitlines()
	print(solve(lines))


if __name__ == "__main__":
	main()
