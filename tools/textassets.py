# usage: textassets.py data.unity3d OUT_DIR  (needs UnityPy)
import sys, os, UnityPy
out = sys.argv[2]; os.makedirs(out, exist_ok=True)
n = 0
for o in UnityPy.load(sys.argv[1]).objects:
    if o.type.name == 'TextAsset':
        t = o.read(); name = os.path.basename(t.m_Name) or 'unnamed'
        data = t.m_Script.encode('utf-8', 'surrogateescape')
        open(os.path.join(out, f'{name}.{o.path_id}'), 'wb').write(data); n += 1
        print(name, len(data), data[:40])
print('TextAssets', n)
