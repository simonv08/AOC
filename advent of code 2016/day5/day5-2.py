from pathlib import Path
import hashlib
import time

door = Path(__file__).with_name("day5.txt").read_text().rstrip("\r\n")
t0 = time.perf_counter()
password = [""] * 8
index = 0
filled = 0
while filled < 8:
    digest = hashlib.md5(f"{door}{index}".encode()).hexdigest()
    if digest.startswith("00000") and digest[5] in "01234567":
        position = int(digest[5])
        if not password[position]:
            password[position] = digest[6]
            filled += 1
    index += 1
ans = "".join(password)
print(f"{ans} ({(time.perf_counter() - t0) * 1000:.2f} ms)")
