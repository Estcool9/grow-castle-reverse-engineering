# Static float/int constants of one class, read from the stores in its .cctor
import os, re, subprocess, struct, sys
here = os.path.dirname(os.path.abspath(__file__))
cls = sys.argv[1]
sys.path.insert(0, here)
src = open('il2cpp/dump.cs', encoding='utf-8', errors='replace').read().replace('\r', '')
from il2cpp_index import types, members
body = dict(types(src))[cls]
fields = {int(m[3], 16): (m[1], m[2]) for m in re.finditer(r'static (?:readonly )?(\w+) (\w+); // (0x[0-9A-F]+)', body)}
asm = subprocess.run([sys.executable, os.path.join(here, 'disasm.py'), 'il2cpp/libil2cpp.so', 'il2cpp/script.json', cls + '$$.cctor'], capture_output=True, text=True).stdout
reg, out = {}, {}
def imm(x): return int(x.lstrip('#'), 0)
for line in asm.splitlines():
    m = re.match(r'[0-9a-f]+ (\S+) (.*?)(?:  ; = (\S+))?$', line)
    if not m: continue
    op, a, note = m[1], [p.strip() for p in m[2].split(',')], m[3]
    if note and op == 'ldr' and a[0][0] == 'q': reg[a[0]] = ('vec', bytes.fromhex(note[2:]))
    elif note and op == 'ldr': reg[a[0]] = ('lit', float(note))
    elif op in ('mov', 'fmov') and a[1].startswith('#'): reg[a[0]] = ('lit', float(a[1][1:])) if op == 'fmov' else ('int', imm(a[1]) & 0xffffffffffffffff)
    elif op == 'mov' and a[1] in reg: reg[a[0]] = reg[a[1]]
    elif op == 'fmov' and a[1] in reg:
        k, v = reg[a[1]]; reg[a[0]] = ('lit', struct.unpack('<f', struct.pack('<I', v & 0xffffffff))[0]) if k == 'int' else (k, v)
    elif op == 'movk':
        sh = imm(a[2].split()[-1]) if len(a) > 2 else 0
        reg[a[0]] = ('int', (reg.get(a[0], ('int', 0))[1] & ~(0xffff << sh)) | (imm(a[1]) << sh))
    elif op in ('str', 'stur') and a[0][0] == 'q' and reg.get(a[0], ('',))[0] == 'vec':
        mem = re.search(r'\[x\d+(?:, #(\w+))?\]', m[2])
        off = int(mem[1], 0) if mem and mem[1] else 0
        for o, (t, name) in fields.items():
            if off <= o < off + 16:
                fmt = {'double': '<d', 'float': '<f', 'long': '<q'}.get(t, '<i')
                val = struct.unpack_from(fmt, reg[a[0]][1], o - off)[0]
                out[o] = (name, round(val, 6) if isinstance(val, float) else val)
    elif op in ('str', 'stp'):
        mem = re.search(r'\[(x\d+)(?:, #(\w+))?\]', m[2])
        if not mem: continue
        off = int(mem[2], 0) if mem[2] else 0
        for i, r in enumerate(a[:2] if op == 'stp' else a[:1]):
            if r in reg or r in ('wzr', 'xzr'):
                k, v = reg.get(r, ('int', 0)); width = 8 if r[0] in 'xd' else 4
                o = off + i * width
                for j in range(2 if width == 8 else 1):
                    f = fields.get(o + 4 * j)
                    if not f: continue
                    if k == 'int':
                        word = (v >> (32 * j)) & 0xffffffff
                        val = struct.unpack('<f', struct.pack('<I', word))[0] if f[0] == 'float' else word
                    else: val = v
                    out[o + 4 * j] = (f[1], round(val, 6) if isinstance(val, float) else val)
print(cls, len(fields), 'fields,', len(out), 'recovered')
for o in sorted(out): print(f'{o:#x} {out[o][0]} = {out[o][1]}')
