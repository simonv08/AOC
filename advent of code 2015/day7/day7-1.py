from __future__ import annotations

from pathlib import Path


MASK = 0xFFFF


def parse_instructions(lines: list[str]) -> dict[str, list[str]]:
	"""Turn each instruction line into tokens we can evaluate later."""
	rules: dict[str, list[str]] = {}
	for line in lines:
		clean_line = line.strip()
		if not clean_line:
			continue
		expression, destination = clean_line.split(" -> ")
		rules[destination] = expression.split()
	return rules


def evaluate_wire(target: str, rules: dict[str, list[str]]) -> int:
	"""Compute the signal for a wire using recursion + memoization."""
	known_values: dict[str, int] = {}

	def resolve_token(token: str) -> int:
		# Base case: a number like "123"
		if token.isdigit():
			return int(token) & MASK

		# If we've already computed this wire, reuse it
		if token in known_values:
			return known_values[token]

		parts = rules[token]

		# Single token: "x -> y"
		if len(parts) == 1:
			value = resolve_token(parts[0])

		# Two tokens: "NOT x -> y"
		elif len(parts) == 2:
			value = (~resolve_token(parts[1])) & MASK

		# Three tokens: "x AND y -> z", "x LSHIFT 2 -> z", etc.
		else:
			left, op, right = parts
			if op == "AND":
				value = resolve_token(left) & resolve_token(right)
			elif op == "OR":
				value = resolve_token(left) | resolve_token(right)
			elif op == "LSHIFT":
				value = (resolve_token(left) << int(right)) & MASK
			elif op == "RSHIFT":
				value = resolve_token(left) >> int(right)
			else:
				raise ValueError(f"Unknown operation: {op}")

		known_values[token] = value & MASK
		return known_values[token]

	return resolve_token(target)


def main() -> None:
	input_path = Path(__file__).with_name("day7.txt")
	lines = input_path.read_text(encoding="utf-8").splitlines()
	rules = parse_instructions(lines)
	result = evaluate_wire("a", rules)
	print(result)


if __name__ == "__main__":
	main()
