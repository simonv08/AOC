import os
import time
from pathlib import Path
from urllib.error import HTTPError
from urllib.request import Request, urlopen


YEAR = 2015
DAYS = range(10, 26)
BASE_DIR = Path(__file__).parent / f"advent of code {YEAR}"


def session_from_env_file() -> str | None:
    env_path = Path(__file__).with_name(".env")
    if not env_path.exists():
        return None

    for line in env_path.read_text(encoding="utf-8").splitlines():
        line = line.strip()
        if not line or line.startswith("#"):
            continue
        if line.startswith("export "):
            line = line.removeprefix("export ").lstrip()
        key, separator, value = line.partition("=")
        if separator and key.strip() == "AOC_SESSION":
            value = value.strip()
            if value[:1] in {"'", '"'}:
                if value[-1:] != value[:1]:
                    raise ValueError("Malformed AOC_SESSION entry in .env")
                value = value[1:-1]
            return value or None
    return None


def download_inputs() -> None:
    session = os.environ.get("AOC_SESSION") or session_from_env_file()
    if not session:
        raise RuntimeError(
            "Set AOC_SESSION in the environment or workspace .env file first"
        )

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
