import sys
import os


def first_basement_position(input_str: str) -> int:
	floor = 0
	for i, ch in enumerate(input_str, start=1):
		if ch == "(":
			floor += 1
		elif ch == ")":
			floor -= 1
		if floor < 0:
			return i
	return 0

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
	print(first_basement_position(s))


if __name__ == "__main__":
	main()

