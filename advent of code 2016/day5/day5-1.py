from pathlib import Path
import hashlib
import time

door = Path(__file__).with_name("day5.txt").read_text().rstrip("\r\n")
t0 = time.perf_counter()
password = []
index = 0
while len(password) < 8:
    digest = hashlib.md5(f"{door}{index}".encode()).hexdigest()
    if digest.startswith("00000"):
        password.append(digest[5])
    index += 1
ans = "".join(password)
print(f"{ans} ({(time.perf_counter() - t0) * 1000:.2f} ms)")
