from pathlib import Path
import time


def minimum_instructions(barcode: str) -> int:
    for length in range(1, len(barcode) + 1):
        instructions = ["?"] * length
        for index, color in enumerate(barcode):
            if color == "?":
                continue
            instruction_index = index % length
            if instructions[instruction_index] not in {"?", color}:
                break
            instructions[instruction_index] = color
        else:
            return length

    raise ValueError(f"No valid instruction sequence for {barcode!r}")


def solve(barcodes: list[str]) -> int:
    return sum(minimum_instructions(barcode) for barcode in barcodes)


def main() -> None:
    data = Path(__file__).with_name("day4.txt").read_text().rstrip("\r\n")
    barcodes = data.splitlines()

    t0 = time.perf_counter()
    answer = solve(barcodes)
    print(f"{answer} ({(time.perf_counter() - t0) * 1000:.2f} ms)")


if __name__ == "__main__":
    main()
