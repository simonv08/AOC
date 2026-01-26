import sys
from pathlib import Path
from typing import Optional
import os


def calculate_floor(input_str: str) -> int:
	floor = 0
	for ch in input_str:
		if ch == "(":
			floor += 1
		elif ch == ")":
			floor -= 1
	return floor

def main():
	if len(sys.argv) > 1:
		s = sys.argv[1].strip()
	else:
		if os.path.exists("day 1-1"):
			with open("day 1-1", "r", encoding="utf-8") as f:
				s = f.read().strip()
		elif os.path.exists("day 1-1.txt"):
			with open("day 1-1.txt", "r", encoding="utf-8") as f:
				s = f.read().strip()
		else:
			s = input("").strip()
	print(calculate_floor(s))


if __name__ == "__main__":
	main()

