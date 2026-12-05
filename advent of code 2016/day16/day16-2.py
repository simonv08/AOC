from pathlib import Path
import time

seed = Path(__file__).with_name("day16.txt").read_text().strip()
t0 = time.perf_counter()
bits = seed
while len(bits) < 35651584:
    bits += "0" + bits[::-1].translate(str.maketrans("01", "10"))
bits = bits[:35651584]
while len(bits) % 2 == 0:
    bits = "".join("1" if bits[i] == bits[i + 1] else "0"
                   for i in range(0, len(bits), 2))
ans = bits
print(f"{ans} ({(time.perf_counter() - t0) * 1000:.2f} ms)")
