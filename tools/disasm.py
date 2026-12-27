#!/usr/bin/env python3
"""Annotated ARM64 listing of IL2CPP methods.

usage: python3 -I disasm.py libil2cpp.so script.json 'Class$$Method' ...
Names bl/b targets from script.json and prints the value of constants loaded through adrp+ldr.
Each method ends where the next known method starts. Needs python3-capstone.
"""
import bisect, json, struct, sys
from capstone import CS_ARCH_ARM64, CS_MODE_ARM, Cs
from capstone.arm64 import ARM64_OP_IMM, ARM64_OP_MEM, ARM64_OP_REG


def segments(blob):
    """(vaddr, offset, filesz) of the PT_LOAD segments of an ELF64."""
    phoff, = struct.unpack_from("<Q", blob, 32)
    size, num = struct.unpack_from("<HH", blob, 54)
    for i in range(num):
        kind, _, off, va, _, filesz = struct.unpack_from("<IIQQQQ", blob, phoff + i * size)
        if kind == 1:
            yield va, off, filesz


def main(so, script, *wanted):
    blob = open(so, "rb").read()
    segs = list(segments(blob))

    def offset(va):
        return next((o + va - v for v, o, n in segs if v <= va < v + n), None)

    methods = json.load(open(script, encoding="utf-8"))["ScriptMethod"]
    names = {m["Address"]: m["Name"] for m in methods}
    starts = sorted(names)
    md = Cs(CS_ARCH_ARM64, CS_MODE_ARM)
    md.detail = True
    for w in wanted:
        for va in [a for a, n in names.items() if n == w]:
            i = bisect.bisect_right(starts, va)
            end = min(starts[i] if i < len(starts) else va + 2048, va + 6000)
            print(f"== {w} @ {va:#x} ({end - va} bytes)")
            pages = {}
            for ins in md.disasm(blob[offset(va):offset(va) + end - va], va):
                note, ops = "", ins.operands
                if ins.mnemonic == "adrp":
                    pages[ops[0].reg] = ops[1].imm
                elif ins.mnemonic in ("bl", "b") and ops[0].type == ARM64_OP_IMM:
                    note = names.get(ops[0].imm, "")
                elif ins.mnemonic == "ldr" and len(ops) == 2 and ops[1].type == ARM64_OP_MEM and ops[1].mem.base in pages:
                    at = offset(pages[ops[1].mem.base] + ops[1].mem.disp)
                    reg = ins.reg_name(ops[0].reg)
                    fmt = {"s": "<f", "d": "<d", "w": "<i", "x": "<q"}.get(reg[0])
                    if at is not None and fmt:
                        note = f"= {struct.unpack_from(fmt, blob, at)[0]}"
                    elif at is not None and reg[0] == "q":
                        note = f"= 0x{blob[at:at + 16].hex()}"
                if ops and ops[0].type == ARM64_OP_REG and ins.mnemonic not in ("adrp", "str", "stp", "cmp"):
                    pages.pop(ops[0].reg, None)
                print(f"{ins.address:x} {ins.mnemonic} {ins.op_str}" + (f"  ; {note}" if note else ""))


if __name__ == "__main__":
    main(*sys.argv[1:])
