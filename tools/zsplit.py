#!/usr/bin/env python3
"""Split a zword sweep export into one pseudo-C file per game class. Output is private: never commit it.

usage: python3 -I zsplit.py PSEUDO_TSV NAMES_TSV GAME_TSV NEW_OUT_DIR
  PSEUDO_TSV  zword sweep-export output (address, status, base64 pseudo-code, ...)
  NAMES_TSV   rva<TAB>name for every IL2CPP method
  GAME_TSV    rva<TAB>class<TAB>method for the game's own methods
"""
import base64
import collections
import os
import re
import sys

if len(sys.argv) != 5:
    sys.exit(__doc__)
pseudo, names_path, game_path, out = sys.argv[1:]


def rows(path):
    with open(path, encoding="utf-8") as f:
        for line in f:
            yield line.rstrip("\n").split("\t")


names = {int(r[0]): r[1] for r in rows(names_path)}
game = {int(r[0]): r[1] for r in rows(game_path)}
os.makedirs(out)


def named(match):
    return names.get(int(match.group(1), 16), match.group(0))


files, stats, seen = collections.defaultdict(list), collections.Counter(), set()
for address, status, code in (r[:3] for r in rows(pseudo)):
    rva = int(address, 16)
    if rva not in game:
        continue
    seen.add(rva)
    stats[status] += 1
    text = re.sub(r"\bsub_([0-9a-f]+)\b", named, base64.b64decode(code).decode("utf-8", "replace"))
    cls = re.sub(r"[^\w.-]", "_", game[rva])[:120]
    files[cls].append(f"// {names.get(rva, address)} @ {address} [{status}]\n{text}\n")
for cls, parts in files.items():
    with open(os.path.join(out, cls + ".c"), "w", encoding="utf-8") as f:
        f.write("\n".join(parts))
print(dict(stats), "missing", len(set(game) - seen), "of", len(game), "files", len(files))
