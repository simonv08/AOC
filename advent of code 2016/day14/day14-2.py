from collections import deque
from pathlib import Path
import hashlib
import re
import time

salt = Path(__file__).with_name("day14.txt").read_text().strip()

def make_hash(index):
    value = f"{salt}{index}".encode()
    digest = hashlib.md5(value).hexdigest()
    for _ in range(2016):
        digest = hashlib.md5(digest.encode()).hexdigest()
    return digest

t0 = time.perf_counter()
hashes = deque(make_hash(i) for i in range(1001))
keys = 0
index = 0
while True:
    triple = re.search(r"(.)\1\1", hashes[0])
    if triple and any(triple[1] * 5 in value for value in list(hashes)[1:]):
        keys += 1
        if keys == 64:
            ans = index
            break
    hashes.popleft()
    index += 1
    hashes.append(make_hash(index + 1000))
print(f"{ans} ({(time.perf_counter() - t0) * 1000:.2f} ms)")
