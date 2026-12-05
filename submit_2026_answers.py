import argparse
import os
import subprocess
import sys
import time
from html.parser import HTMLParser
from pathlib import Path
from urllib.error import HTTPError
from urllib.parse import urlencode
from urllib.request import Request, urlopen

from download_2026_inputs import session_from_env_file


YEAR = 2026
DAYS = range(1, 26)
BASE_DIR = Path(__file__).parent / f"advent of code {YEAR}"


class ResponseText(HTMLParser):
    def __init__(self) -> None:
        super().__init__()
        self.parts: list[str] = []

    def handle_data(self, data: str) -> None:
        self.parts.append(data)


def run_solution(day: int, part: int) -> str:
    script = BASE_DIR / f"day{day}" / f"day{day}-{part}.py"
    environment = os.environ.copy()
    environment.pop("AOC_SESSION", None)
    result = subprocess.run(
        [sys.executable, str(script)],
        capture_output=True,
        text=True,
        env=environment,
    )
    if result.returncode:
        raise RuntimeError(
            f"Solution failed for day {day} part {part}: {result.stderr.strip()}"
        )
    output = result.stdout.strip()
    if not output:
        raise RuntimeError(f"Solution produced no answer for day {day} part {part}")
    answer_line = output.splitlines()[0]
    answer_tokens = answer_line.rsplit(":", 1)[-1].strip().split()
    if not answer_tokens:
        raise RuntimeError(f"Solution produced no answer for day {day} part {part}")
    return answer_tokens[0]


def submit_answer(session: str, day: int, part: int, answer: str) -> str:
    request = Request(
        f"https://adventofcode.com/{YEAR}/day/{day}/answer",
        data=urlencode({"level": str(part), "answer": answer}).encode(),
        headers={
            "Cookie": f"session={session}",
            "Content-Type": "application/x-www-form-urlencoded",
            "User-Agent": "Personal Advent of Code answer submitter",
        },
    )
    try:
        with urlopen(request, timeout=30) as response:
            page = response.read().decode("utf-8")
    except HTTPError as error:
        raise RuntimeError(
            f"Submission failed for day {day} part {part} (HTTP {error.code})"
        ) from error

    parser = ResponseText()
    parser.feed(page)
    message = " ".join(parser.parts)
    if "That's the right answer!" in message:
        return "accepted"
    if (
        "You don't seem to be solving the right level" in message
        or "Did you already complete it?" in message
    ):
        return "already complete"
    if "too recently" in message:
        return "rate limited"
    if "That's not the right answer" in message:
        return "incorrect"
    raise RuntimeError(
        f"Unrecognized response for day {day} part {part}; stopping submissions"
    )


def main() -> None:
    parser = argparse.ArgumentParser(description="Submit 2026 Advent of Code answers.")
    parser.add_argument(
        "--day",
        type=int,
        choices=range(1, 26),
        help="Submit only this day's answers (defaults to days 1–25)",
    )
    parser.add_argument(
        "--dry-run",
        action="store_true",
        help="Calculate and display answers without submitting them",
    )
    args = parser.parse_args()

    days = (args.day,) if args.day is not None else DAYS
    answers = [
        (day, part, run_solution(day, part))
        for day in days
        for part in ((1,) if day == 25 else (1, 2))
    ]
    if args.dry_run:
        for day, part, answer in answers:
            print(f"Day {day} part {part}: {answer}")
        return

    session = os.environ.get("AOC_SESSION") or session_from_env_file()
    if not session:
        raise RuntimeError(
            "Set AOC_SESSION in the environment or workspace .env file first"
        )

    for index, (day, part, answer) in enumerate(answers):
        if index:
            time.sleep(15)
        status = submit_answer(session, day, part, answer)
        print(f"Day {day} part {part}: {status}")
        if status in {"incorrect", "rate limited"}:
            raise RuntimeError(f"Stopped after day {day} part {part}: {status}")


if __name__ == "__main__":
    main()
