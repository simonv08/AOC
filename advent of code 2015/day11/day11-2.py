import time
from pathlib import Path


def valid(password: str) -> bool:
    if any(letter in password for letter in "iol"):
        return False
    if not any(
        ord(password[index]) + 1 == ord(password[index + 1])
        and ord(password[index + 1]) + 1 == ord(password[index + 2])
        for index in range(len(password) - 2)
    ):
        return False

    pairs = set()
    index = 0
    while index < len(password) - 1:
        if password[index] == password[index + 1]:
            pairs.add(password[index])
            index += 2
        else:
            index += 1
    return len(pairs) >= 2


def next_password(password: str) -> str:
    chars = list(password)
    while True:
        index = len(chars) - 1
        while index >= 0 and chars[index] == "z":
            chars[index] = "a"
            index -= 1
        if index < 0:
            raise ValueError("Password overflowed its original length")
        chars[index] = chr(ord(chars[index]) + 1)

        for position, char in enumerate(chars):
            if char in "iol":
                chars[position] = chr(ord(char) + 1)
                chars[position + 1 :] = ["a"] * (len(chars) - position - 1)
                break

        candidate = "".join(chars)
        if valid(candidate):
            return candidate


def main() -> None:
    password = Path(__file__).with_name("day11.txt").read_text().rstrip("\r\n")
    if not password or not password.islower() or not password.isalpha():
        raise ValueError("Input must be a lowercase alphabetic password")

    start = time.perf_counter()
    answer = next_password(next_password(password))
    print(f"{answer} ({(time.perf_counter() - start) * 1000:.2f} ms)")


if __name__ == "__main__":
    main()
