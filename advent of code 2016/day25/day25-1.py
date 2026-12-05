from pathlib import Path
import time

source = [line.split() for line in
          Path(__file__).with_name("day25.txt").read_text().rstrip("\r\n").splitlines()]
t0 = time.perf_counter()
candidate = 0
while True:
    program = [instruction.copy() for instruction in source]
    registers = dict.fromkeys("abcd", 0)
    registers["a"] = candidate
    pc = expected = 0
    seen = set()
    valid = False
    outputs = 0
    while 0 <= pc < len(program):
        state = (pc, tuple(registers.items()), tuple(map(tuple, program)), expected)
        if state in seen:
            valid = outputs > 0
            break
        seen.add(state)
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
        elif op == "tgl":
            target = pc + value(args[0])
            if 0 <= target < len(program):
                instruction = program[target]
                instruction[0] = ("dec" if instruction[0] == "inc" else "inc") if len(instruction) == 2 else (
                    "cpy" if instruction[0] == "jnz" else "jnz"
                )
            pc += 1
        elif op == "out":
            output = value(args[0])
            if output != expected:
                break
            expected ^= 1
            outputs += 1
            pc += 1
    if valid:
        ans = candidate
        break
    candidate += 1
print(f"{ans} ({(time.perf_counter() - t0) * 1000:.2f} ms)")
