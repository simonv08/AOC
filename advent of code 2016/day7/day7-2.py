from pathlib import Path
import re
import time

data = Path(__file__).with_name("day7.txt").read_text().rstrip("\r\n")
addresses = data.splitlines()
t0 = time.perf_counter()
ans = 0
for address in addresses:
    parts = re.split(r"[\[\]]", address)
    supernets, hypernets = parts[::2], parts[1::2]
    abas = {a + b + a for text in supernets
            for a, b, c in zip(text, text[1:], text[2:]) if a == c and a != b}
    babs = {a + b + a for text in hypernets
            for a, b, c in zip(text, text[1:], text[2:]) if a == c and a != b}
    ans += any(aba[1] + aba[0] + aba[1] in babs for aba in abas)
print(f"{ans} ({(time.perf_counter() - t0) * 1000:.2f} ms)")
