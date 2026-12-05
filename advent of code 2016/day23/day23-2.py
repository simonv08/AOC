from pathlib import Path
import time

program = [line.split() for line in
           Path(__file__).with_name("day23.txt").read_text().rstrip("\r\n").splitlines()]
t0 = time.perf_counter()
registers = dict.fromkeys("abcd", 0)
registers["a"] = 12
pc = 0
while 0 <= pc < len(program):
    if pc + 5 < len(program):
        a, b, c, d, e, f = program[pc:pc + 6]
        if (a[0] == "cpy" and b[0] == "inc" and c == ["dec", a[2]]
                and d == ["jnz", a[2], "-2"] and e == ["dec", f[1]]
                and f == ["jnz", e[1], "-5"] and b[1] != a[2]
                and e[1] not in (a[2], b[1])):
            source = registers[a[1]] if a[1] in registers else int(a[1])
            if source > 0 and registers[e[1]] > 0:
                registers[b[1]] += source * registers[e[1]]
                registers[a[2]] = registers[e[1]] = 0
                pc += 6
                continue
    if pc + 2 < len(program):
        a, b, c = program[pc:pc + 3]
        if (a[0] in ("inc", "dec") and b[0] in ("inc", "dec")
                and c == ["jnz", b[1], "-2"] and a[1] != b[1]):
            count = registers[b[1]]
            if (b[0] == "dec" and count > 0) or (b[0] == "inc" and count < 0):
                registers[a[1]] += count if a[0] == "inc" else -count
                registers[b[1]] = 0
                pc += 3
                continue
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
