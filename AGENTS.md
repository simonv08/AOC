# Advent of Code — Agent Rules

## Layout & Files (Pre-Created)
- `advent of code YYYY/dayX/dayX.txt` — Puzzle input (never hardcode).
- `advent of code YYYY/dayX/dayX-1.py` — Part 1 script.
- `advent of code YYYY/dayX/dayX-2.py` — Part 2 script.
- Edit existing files in place; never create duplicate day files. Preserve existing boilerplate.

## Pure Python Standards (3.11+, Stdlib Only)
- **I/O & Timing:** Load via `Path(__file__).with_name("dayX.txt").read_text().rstrip("\r\n")` (preserve leading whitespace/internal blank lines). Wrap only the solve logic (excluding file I/O/parsing) with `time.perf_counter()` and print the answer and solve runtime (e.g., `print(f"{ans} ({(time.perf_counter() - t0) * 1000:.2f} ms)")`).
- **Parsing:** Prefer `re.findall(r"-?\d+", s)` for numeric extraction and `.split("\n\n")` for block inputs.
- **Grids:** Prefer `{(r, c): ch}` dicts (safe `.get()` bounds) or complex coords `r + c*1j` (`* 1j` / `* -1j` for 90° turns) over nested lists; if using lists, check `0 <= r < R and 0 <= c < C`.
- **Performance (<1s target):** Use `set`/`dict` lookups, `@functools.cache` for DP, `deque` for BFS, `heapq` for Dijkstra/A*, `itertools` (`pairwise`, `combinations`, `product`), `math.lcm`/`gcd`, and `pow(a, b, m)`. Detect cycles rather than simulating huge Part 2 step counts.

## Workflow (Token-Efficient)
1. **Scoped Reads:** Only read the target `dayX` files; do not scan other days/years unless asked.
2. **Verify First:** Test against prompt examples (or `example.txt` if present) before finalizing.
3. **Part 2:** Copy/adapt parsing and core logic from `dayX-1.py` into `dayX-2.py` without modifying `dayX-1.py`.
4. **Hints:** When asked for a hint, name the bottleneck or edge case concisely without rewriting the file.