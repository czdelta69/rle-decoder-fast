import os

in_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
name = next(n for n in os.listdir(in_dir) if n.endswith(".in"))
with open(os.path.join(in_dir, name), "rb") as f:
    data = f.read()

out = bytearray()
letter = 0
count = 0
for ch in data:
    if 97 <= ch <= 122:
        if count:
            out += bytes([letter]) * count
            count = 0
        letter = ch
    elif 48 <= ch <= 57:
        count = count * 10 + ch - 48
if count:
    out += bytes([letter]) * count
out += b"\n"

with open(os.path.join(out_dir, name[:-3] + ".out"), "wb") as f:
    f.write(out)
