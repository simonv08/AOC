from pathlib import Path
import time

program = Path(__file__).with_name("day12.txt").read_text().rstrip("\r\n").splitlines()
t0 = time.perf_counter()
registers = dict.fromkeys("abcd", 0)
pc = 0
while 0 <= pc < len(program):
    op, *args = program[pc].split()
    if op == "cpy":
        value = registers[args[0]] if args[0] in registers else int(args[0])
        if args[1] in registers:
            registers[args[1]] = value
        pc += 1
    elif op == "inc":
        registers[args[0]] += 1
        pc += 1
    elif op == "dec":
        registers[args[0]] -= 1
        pc += 1
    else:
        value = registers[args[0]] if args[0] in registers else int(args[0])
        offset = registers[args[1]] if args[1] in registers else int(args[1])
        pc += offset if value != 0 else 1
ans = registers["a"]
print(f"{ans} ({(time.perf_counter() - t0) * 1000:.2f} ms)")
