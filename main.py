import os
from itertools import chain

LT = [bytes([i]) for i in range(256)]
M01 = bytes(0 if i == 0 else 1 for i in range(256))
MFF = bytes(0 if i == 0 else 255 for i in range(256))
CB = [str(i + 1).encode() for i in range(64)]
PAIR = {(c, n): LT[c] + CB[n] for c in range(97, 123) for n in range(64)}
fb = int.from_bytes

in_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")

name = next(nm for nm in os.listdir(in_dir) if nm.endswith(".in"))
with open(os.path.join(in_dir, name), "rb") as f:
    s = f.read().rstrip(b"\r\n")

n = len(s)
x = fb(s, "little")
y = (x ^ (x >> 8)).to_bytes(n, "little")
letters = (x & fb(y.translate(MFF), "little")).to_bytes(n, "little").translate(None, b"\x00")
del x
parts = y.translate(M01).split(b"\x01")
del y
parts.pop()

try:
    out = b"".join(map(PAIR.__getitem__, zip(letters, map(len, parts))))
except KeyError:
    lens = list(map(len, parts))
    cache = {v: str(v + 1).encode() for v in set(lens)}
    counts = list(map(cache.__getitem__, lens))
    out = b"".join(chain.from_iterable(zip(map(LT.__getitem__, letters), counts)))

os.makedirs(out_dir, exist_ok=True)
with open(os.path.join(out_dir, name[:-3] + ".out"), "wb") as f:
    f.write(out + b"\n")
