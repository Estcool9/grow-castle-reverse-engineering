#!/usr/bin/env python3
"""Query an Il2CppDumper dump.cs for one assembly.

usage: python3 -I il2cpp_index.py dump.cs names [Scripts.dll]
       python3 -I il2cpp_index.py dump.cs show  ClassName...   (fields and method RVAs)
       python3 -I il2cpp_index.py dump.cs grep  REGEX          (Class: member, within Scripts.dll)
"""
import re, sys

HEAD = re.compile(r"^(?:\[.*\n)*[^\n/]*?\b(?:class|struct|enum|interface) ([^\n:]+?)(?: :[^\n]*)? // TypeDefIndex: (\d+)", re.M)


def types(text, image="Scripts.dll"):
    imgs = sorted((int(m[2]), m[1]) for m in re.finditer(r"^// Image \d+: (\S+) - (\d+)", text, re.M))
    start = next(s for s, n in imgs if n == image)
    end = next((s for s, _ in imgs if s > start), 10**9)
    heads = list(HEAD.finditer(text))
    for i, m in enumerate(heads):
        if start <= int(m[2]) < end:
            stop = heads[i + 1].start() if i + 1 < len(heads) else len(text)
            yield m[1].strip(), text[m.start():stop].split("\n// Namespace:")[0]


def members(body):
    """Yield one line per field or method, methods prefixed with their RVA."""
    rva = None
    for line in body.splitlines():
        s = line.strip()
        r = re.match(r"// RVA: (0x[0-9A-F]+)", s)
        if r:
            rva = r[1]
        elif s.endswith("{ }") and "(" in s:
            yield f"{rva} {s[:-4]}"
            rva = None
        elif ";" in s and not s.startswith(("//", "[", "|")):
            yield s


def main(path, cmd, *args):
    text = open(path, encoding="utf-8", errors="replace").read().replace("\r", "")
    if cmd == "names":
        names = [n for n, _ in types(text, *args)]
        print(len(names))
        print(" ".join(n for n in names if "<" not in n and "." not in n))
        return
    for name, body in types(text):
        if cmd == "show" and name in args:
            print(f"== {name}")
            print("\n".join(members(body)))
        elif cmd == "grep":
            for m in members(body):
                if re.search(args[0], m, re.I):
                    print(f"{name}: {m}")


if __name__ == "__main__":
    main(*sys.argv[1:])
