from __future__ import annotations

from pathlib import Path


def memory_length(literal: str) -> int:
	length = 0
	index = 1
	end = len(literal) - 1

	while index < end:
		char = literal[index]
		if char != "\\":
			length += 1
			index += 1
			continue

		next_char = literal[index + 1]
		if next_char in ("\\", '"'):
			length += 1
			index += 2
			continue
		if next_char == "x":
			length += 1
			index += 4
			continue

		raise ValueError(f"Unexpected escape sequence in: {literal}")

	return length


def solve(lines: list[str]) -> int:
	code_total = 0
	memory_total = 0

	for line in lines:
		literal = line.strip()
		if not literal:
			continue
		code_total += len(literal)
		memory_total += memory_length(literal)

	return code_total - memory_total


def main() -> None:
	input_path = Path(__file__).with_name("day8.txt")
	lines = input_path.read_text(encoding="utf-8").splitlines()
	print(solve(lines))


if __name__ == "__main__":
	main()
