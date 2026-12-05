from pathlib import Path
import time

program = [line.split() for line in
           Path(__file__).with_name("day23.txt").read_text().rstrip("\r\n").splitlines()]
t0 = time.perf_counter()
registers = dict.fromkeys("abcd", 0)
registers["a"] = 7
pc = 0
while 0 <= pc < len(program):
    op, *args = program[pc]
    value = lambda x: registers[x] if x in registers else int(x)
    if op == "cpy":
        if args[1] in registers:
            registers[args[1]] = value(args[0])
        pc += 1
    elif op in ("inc", "dec"):
        if args[0] in registers:
            registers[args[0]] += 1 if op == "inc" else -1
        pc += 1
    elif op == "jnz":
        pc += value(args[1]) if value(args[0]) != 0 else 1
    else:
        target = pc + value(args[0])
        if 0 <= target < len(program):
            instruction = program[target]
            instruction[0] = ("dec" if instruction[0] == "inc" else "inc") if len(instruction) == 2 else (
                "cpy" if instruction[0] == "jnz" else "jnz"
            )
        pc += 1
ans = registers["a"]
print(f"{ans} ({(time.perf_counter() - t0) * 1000:.2f} ms)")
