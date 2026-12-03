import os
import time
from pathlib import Path
from urllib.error import HTTPError
from urllib.request import Request, urlopen


YEAR = 2015
DAYS = range(10, 26)
BASE_DIR = Path(__file__).parent / f"advent of code {YEAR}"


def download_inputs() -> None:
    session = os.environ.get("AOC_SESSION")
    if not session:
        raise RuntimeError("Set AOC_SESSION to a rotated Advent of Code session token first")

    requested = 0
    for day in DAYS:
        destination = BASE_DIR / f"day{day}" / f"day{day}.txt"
        if destination.exists() and destination.stat().st_size:
            print(f"Skipping day {day}: input file is not empty")
            continue

        if requested:
            time.sleep(15)

        request = Request(
            f"https://adventofcode.com/{YEAR}/day/{day}/input",
            headers={
                "Cookie": f"session={session}",
                "User-Agent": "Personal Advent of Code input downloader",
            },
        )
        try:
            with urlopen(request, timeout=30) as response:
                content = response.read().decode("utf-8")
        except HTTPError as error:
            raise RuntimeError(
                f"Failed to download day {day} input (HTTP {error.code})"
            ) from error

        if not content.strip() or content.lstrip().lower().startswith("<!doctype html"):
            raise RuntimeError(
                f"Day {day} returned an empty or HTML response; input was not written"
            )

        destination.write_text(content, encoding="utf-8")
        requested += 1
        print(f"Downloaded day {day} input")


if __name__ == "__main__":
    download_inputs()
